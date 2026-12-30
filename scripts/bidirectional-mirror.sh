#!/usr/bin/env bash
# Bidirectional mirror between GitHub and GitLab.
# Syncs branches and tags both ways using a temporary bare mirror clone.
#
# Required env:
#   GITHUB_REPO  - https://github.com/<user>/<repo>.git
#   GITLAB_REPO  - https://gitlab.com/<user>/<repo>.git
# Optional:
#   GITHUB_TOKEN - token for GitHub (embedded in URL for non-interactive use)
#   GITLAB_TOKEN - token for GitLab
#   WORKDIR      - temp dir (default: mktemp)
set -euo pipefail

: "${GITHUB_REPO:?Set GITHUB_REPO}"
: "${GITLAB_REPO:?Set GITLAB_REPO}"

auth_url() {
  local url="$1" token="$2" user="$3"
  if [ -n "$token" ]; then
    # insert token
    echo "$url" | sed -E "s#https://#https://${user}:${token}@#"
  else
    echo "$url"
  fi
}

GITHUB_AUTH="$(auth_url "$GITHUB_REPO" "${GITHUB_TOKEN:-}" "x-access-token")"
GITLAB_AUTH="$(auth_url "$GITLAB_REPO" "${GITLAB_TOKEN:-}" "oauth2")"

WORKDIR="${WORKDIR:-$(mktemp -d /tmp/opencode/dsc-mirror.XXXXXX)}"
REPO_DIR="$WORKDIR/repo.git"
cleanup() { rm -rf "$WORKDIR"; }
trap cleanup EXIT

echo "==> Cloning mirror from GitHub..."
if git clone --mirror "$GITHUB_AUTH" "$REPO_DIR" 2>/dev/null; then
  echo "Cloned from GitHub."
else
  echo "GitHub clone failed, trying GitLab..."
  git clone --mirror "$GITLAB_AUTH" "$REPO_DIR"
fi

cd "$REPO_DIR"
git remote set-url origin "$GITHUB_AUTH"
git remote add gitlab "$GITLAB_AUTH" 2>/dev/null || git remote set-url gitlab "$GITLAB_AUTH"

echo "==> Fetching from both remotes..."
git fetch origin --prune --tags || true
git fetch gitlab --prune --tags || true

echo "==> Pushing to GitHub..."
git push --mirror origin || echo "WARN: push to GitHub failed (check permissions/conflicts)"

echo "==> Pushing to GitLab..."
git push --mirror gitlab || echo "WARN: push to GitLab failed (check permissions/conflicts)"

echo "==> Mirror sync complete."
