# Contributing to Soaig

Thank you for your interest. Bug reports, documentation, plugins and code are all welcome.

## Before you start

- For a small fix, open a pull request directly.
- For a new feature or a change of behavior, open an issue first, so that we agree on the direction before you spend time on it.
- Architecture decisions are recorded in [`docs/adr`](https://github.com/soaig-org/soaig-core/tree/main/docs/adr) in soaig-core. A change that contradicts one comes with a new record.

## Pull requests

1. Fork the repository and create a branch.
2. Write the tests with the code. CI checks the coverage, always above 95%.
3. Run the checks described in the README of the repository. `AGENTS.md` sums up its structure and its rules.
4. Sign off your commits (see below) and open the pull request.

Keep a pull request to one subject. Explain why the change is needed; the diff already shows what it does.

## Commit messages

They follow [Conventional Commits](https://www.conventionalcommits.org/), in 72 characters at most, for example `fix: reject keys that have expired`. The types are feat, fix, docs, test, refactor, perf, build, ci and chore.

Each repository has Git hooks that check this, the format and the absence of secrets. Install [lefthook](https://github.com/evilmartians/lefthook), then run `lefthook install` once.

## Sign your work

Soaig uses the [Developer Certificate of Origin](https://developercertificate.org/). By adding a `Signed-off-by` line, you certify that you have the right to submit the code under the project's license:

```bash
git commit -s
```

## Plugins

Official plugins live in soaig-core. To publish your own, start from [soaig-plugin-template](https://github.com/soaig-org/soaig-plugin-template) and keep it in your own repository.

## License

Contributions are accepted under the [Apache License 2.0](LICENSE).
