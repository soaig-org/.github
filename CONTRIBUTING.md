# Contributing to Soaig

Thank you for your interest. Bug reports, documentation, plugins and code are all welcome.

## Before you start

- For a small fix, open a pull request directly.
- For a new feature or a change of behavior, open an issue first, so that we agree on the direction before you spend time on it.
- Architecture decisions are recorded in [`docs/adr`](https://github.com/soaig-org/soaig-core/tree/main/docs/adr) in soaig-core. A change that contradicts one comes with a new record.

## Pull requests

1. Fork the repository and create a branch.
2. Write the tests with the code. Line coverage stays above 95%, and CI checks it.
3. Run the checks described in the README of the repository.
4. Sign off your commits (see below) and open the pull request.

Keep a pull request to one subject. Explain why the change is needed; the diff already shows what it does.

Commit subjects are short and in the imperative mood, for example `Reject keys that have expired`.

## Sign your work

Soaig uses the [Developer Certificate of Origin](https://developercertificate.org/). By adding a `Signed-off-by` line, you certify that you have the right to submit the code under the project's license:

```bash
git commit -s
```

## Plugins

Official plugins live in soaig-core. To publish your own, start from [soaig-plugin-template](https://github.com/soaig-org/soaig-plugin-template) and keep it in your own repository.

## License

Contributions are accepted under the [Apache License 2.0](LICENSE).
