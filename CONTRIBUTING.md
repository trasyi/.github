# Contributing

[English](CONTRIBUTING.md) | [日本語](CONTRIBUTING.ja.md)

Trasyi is a personal tool that assumes a single owner. Contributions are welcome, but changes premised on turning it into a public service for many people are out of scope.

## Rules

- Do not include secrets, tokens, real location history, or personal endpoints in code, tests, issues, or commit messages.
- Keep location sharing, external fetching, and network exposure as explicit opt-in, disabled by default.
- Preserve the boundary that raw coordinates are accessible only to the owner.
- Keep comment headings in the one-line emoji format, and write comment text basically in Japanese.
- Write commits in English Conventional Commits format with a GPG signature.

## Verification

Run the verification steps of the target repository as appropriate for your change, and write the results in the pull request.

## Issues and pull requests

- Create one issue per small topic. Split large work into small topics,
  open an issue for each, and link the child issues from the parent issue,
  which keeps only the overall picture.
- As work progresses, add memo comments to the issue at each milestone:
  progress, decisions and their reasons, verification results, and
  remaining work. Before closing an issue, comment the outcome (commits,
  tests/CI, anything unverified) so the issue alone tells the story.
- Use the issue templates (bug report / feature request / task).
  Labels: type `bug` / `enhancement` / `task` / `documentation`,
  priority `priority: high` / `priority: low`,
  state `blocked` / `needs decision`.
- Keep pull requests small and scoped to one issue; link it with
  `Closes #<number>`. Write verification results in the pull request
  and merge only with CI green.
- Commit messages are in English
  [Conventional Commits](https://www.conventionalcommits.org/) format
  and commits are GPG-signed.
- Never write secrets or personal information in issues or pull
  requests; mask them first.
