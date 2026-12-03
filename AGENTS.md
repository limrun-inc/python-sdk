# Agent Instructions

Run `./scripts/lint` and `./scripts/test` before pushing a commit.

Write pull request titles as Conventional Commits (`feat:`, `fix:`, `chore:`). Pull requests are squash-merged,
and release-please reads those titles on `main` to pick the next version and write `CHANGELOG.md`.
