#!/usr/bin/env bash
# Bidirectional mirror between GitHub and GitLab.
# Syncs branches and tags both ways.
#
# Required env:
#   GITHUB_REPO  - https://github.com/<user>/<repo>.git
#   GITLAB_REPO  - https://gitlab.com/<user>/<repo>.git
# Optional:
#   GITHUB_TOKEN - token for GitHub (embedded in URL for non-interactive use)
#   GITLAB_TOKEN - token for GitLab
#   WORKDIR      - temp dir (default: mktemp)
#   FORCE        - set to "1" to force-push (use with care; protected branches may reject)
#   BRANCHES     - space-separated branch list to sync (default: all branches found on either remote)
set -euo pipefail

: "${GITHUB_REPO:?Set GITHUB_REPO}"
: "${GITLAB_REPO:?Set GITLAB_REPO}"

auth_url() {
  local url="$1" token="$2" user="$3"
  if [ -n "$token" ]; then
    echo "$url" | sed -E "s#https://#https://${user}:${token}@#"
  else
    echo "$url"
  fi
}

GITHUB_AUTH="$(auth_url "$GITHUB_REPO" "${GITHUB_TOKEN:-}" "x-access-token")"
GITLAB_AUTH="$(auth_url "$GITLAB_REPO" "${GITLAB_TOKEN:-}" "oauth2")"
WORKDIR="${WORKDIR:-$(mktemp -d /tmp/dsc-mirror.XXXXXX)}"
REPO_DIR="$WORKDIR/repo.git"
cleanup() { rm -rf "$WORKDIR"; }
trap cleanup EXIT

echo "==> Cloning bare repo from GitHub..."
if git clone --bare "$GITHUB_AUTH" "$REPO_DIR" 2>/dev/null; then
  echo "Cloned from GitHub."
  GH_REMOTE="origin"
  cd "$REPO_DIR"
  git remote add gitlab "$GITLAB_AUTH"
  GL_REMOTE="gitlab"
else
  echo "GitHub clone failed, trying GitLab..."
  git clone --bare "$GITLAB_AUTH" "$REPO_DIR"
  GL_REMOTE="origin"
  cd "$REPO_DIR"
  git remote add github "$GITHUB_AUTH"
  GH_REMOTE="github"
fi

echo "==> Fetching from both remotes..."
git fetch "$GH_REMOTE" '+refs/heads/*:refs/remotes/gh/*' --prune || true
git fetch "$GL_REMOTE" '+refs/heads/*:refs/remotes/gl/*' --prune || true
# tags (best effort)
git fetch "$GH_REMOTE" '+refs/tags/*:refs/tags/*' || true
git fetch "$GL_REMOTE" '+refs/tags/*:refs/tags/*' || true

# Collect branch names (only real branches)
declare -A BRANCHES_SEEN
if [ -n "${BRANCHES:-}" ]; then
  for b in $BRANCHES; do BRANCHES_SEEN["$b"]=1; done
else
  for remote in gh gl; do
    while read -r ref; do
      [ -z "$ref" ] && continue
      [ "$ref" = "HEAD" ] && continue
      BRANCHES_SEEN["$ref"]=1
    done < <(git for-each-ref --format='%(refname:strip=3)' "refs/remotes/$remote" 2>/dev/null)
  done
fi

sync_branch() {
  local branch="$1" src_ns="$2" dst_ns="$3" src_remote="$4" dst_remote="$5" dst_name="$6"
  local src_ref="refs/remotes/$src_ns/$branch"
  local dst_ref="refs/remotes/$dst_ns/$branch"
  if ! git show-ref --verify --quiet "$src_ref"; then
    return 0
  fi
  # if dst doesn't have it, push
  if ! git show-ref --verify --quiet "$dst_ref"; then
    echo "  + $branch -> $dst_name (new)"
    git push "$dst_remote" "$src_ref:refs/heads/$branch" && return 0 || { echo "  ! failed to push $branch to $dst_name"; return 1; }
  fi
  local src_sha dst_sha
  src_sha=$(git rev-parse "$src_ref")
  dst_sha=$(git rev-parse "$dst_ref")
  if [ "$src_sha" = "$dst_sha" ]; then
    echo "  = $branch ($dst_name already up to date)"
    return 0
  fi
  # if src is ancestor of dst, nothing to do
  if git merge-base --is-ancestor "$src_sha" "$dst_sha" 2>/dev/null; then
    echo "  = $branch ($dst_name is ahead)"
    return 0
  fi
  # if dst is ancestor of src, fast-forward push
  if git merge-base --is-ancestor "$dst_sha" "$src_sha" 2>/dev/null; then
    echo "  > $branch -> $dst_name (fast-forward)"
    git push "$dst_remote" "$src_ref:refs/heads/$branch" && return 0 || { echo "  ! failed to push $branch to $dst_name"; return 1; }
  fi
  # diverged
  if [ "${FORCE:-0}" = "1" ]; then
    echo "  ! $branch diverged -> force pushing to $dst_name"
    git push --force "$dst_remote" "$src_ref:refs/heads/$branch" && return 0 || { echo "  ! failed to force-push $branch to $dst_name"; return 1; }
  else
    echo "  ! $branch DIVERGED between remotes (skipping; set FORCE=1 to override)"
    return 1
  fi
}

GH_OK=0; GL_OK=0
echo "==> Syncing GitHub -> GitLab..."
for b in "${!BRANCHES_SEEN[@]}"; do
  sync_branch "$b" gh gl "$GH_REMOTE" "$GL_REMOTE" "GitLab" || GL_OK=1
done
echo "==> Syncing GitLab -> GitHub..."
for b in "${!BRANCHES_SEEN[@]}"; do
  sync_branch "$b" gl gh "$GL_REMOTE" "$GH_REMOTE" "GitHub" || GH_OK=1
done

echo "==> Syncing tags..."
git push "$GH_REMOTE" --tags 2>&1 || GH_OK=1
git push "$GL_REMOTE" --tags 2>&1 || GL_OK=1

if [ "$GH_OK" -ne 0 ]; then
  echo "WARN: some refs failed to sync to GitHub (common cause: token lacks 'workflow' scope for .github/workflows files, or diverged branches)."
fi
if [ "$GL_OK" -ne 0 ]; then
  echo "WARN: some refs failed to sync to GitLab (protected branches or diverged branches)."
fi
echo "==> Mirror sync complete."
