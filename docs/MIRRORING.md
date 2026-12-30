# Mirroring (GitHub <-> GitLab)

This repo is set up to be hosted on GitHub and mirrored to GitLab.

## Automatic mirror (GitHub Actions) — push to GitLab

Workflow: `.github/workflows/mirror-gitlab.yml`

On every push to `main`/`master` and on tags, GitHub Actions pushes the same refs to GitLab.

### Required GitHub repo secrets
- `GITLAB_MIRROR_URL` — e.g. `https://gitlab.com/<group>/<repo>.git`
- `GITLAB_MIRROR_TOKEN` — a GitLab Personal/Project Access Token with `write_repository`

The workflow uses an HTTPS push with the token. It is safe to re-run (idempotent).

## Automatic mirror (GitLab CI) — push to GitHub

File: `.gitlab-ci.yml`

On pushes/tags in GitLab, it can push to GitHub if these GitLab CI/CD variables are set:
- `GITHUB_MIRROR_URL` — e.g. `https://github.com/<user>/<repo>.git`
- `GITHUB_MIRROR_TOKEN` — GitHub PAT with `repo` scope

## Bidirectional local mirror script

`scripts/bidirectional-mirror.sh` syncs both ways (GitHub <-> GitLab) for branches and tags.

Usage:
```bash
export GITHUB_REPO="https://github.com/<user>/dsc_yt_t.git"
export GITLAB_REPO="https://gitlab.com/<user>/dsc_yt_t.git"
# optionally embed tokens for non-interactive runs:
# export GITHUB_TOKEN=...  GITLAB_TOKEN=...
bash scripts/bidirectional-mirror.sh
```

Notes:
- The script uses a temporary bare mirror clone and `--prune`.
- For true bidirectional safety, avoid force-pushes and conflicting simultaneous commits on both remotes.
- Prefer one primary remote (GitHub) + automatic push mirror to GitLab; use the bidirectional script when you really need two-way sync.
