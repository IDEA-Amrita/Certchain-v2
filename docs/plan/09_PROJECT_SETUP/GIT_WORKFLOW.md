# Git workflow
- `main` is protected: pull request, green CI, one senior review.
- One branch per phase: `phase/NN-short-name`; fixes: `fix/short-name`.
- Conventional commits. Rebase on `main` before review. Squash merge.
- Migrations are never edited after merge; add a new one.
- A leaked secret is rotated immediately; removing the commit is not enough.
