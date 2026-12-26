# soaig-org/.github, instructions for coding agents

Shared files of the organization that builds [Soaig](https://github.com/soaig-org/soaig-core), the minimalist, open source API Gateway + APP Gateway + AI Gateway + WAF. GitHub applies them to every repository that does not have its own.

## Structure

| File | Role |
| --- | --- |
| `profile/README.md` | Public page of the organization |
| `assets/profile/` | Images of that page, drawn by `generate.py` |
| `assets/` | Logos, and the social previews of the repositories |
| `CONTRIBUTING.md`, `SECURITY.md`, `SUPPORT.md`, `CODE_OF_CONDUCT.md` | Community files |
| `GOVERNANCE.md`, `MAINTAINERS.md`, `ADOPTERS.md` | Who decides, who maintains, who uses Soaig. Never add a person or a user without their agreement |
| `ISSUE_TEMPLATE/`, `PULL_REQUEST_TEMPLATE.md` | Issue and pull request forms |

## Rules of this repository

- A change here shows at once in every repository. Check that it is true for all of them.
- Do not edit the images of `assets/profile/` by hand: change `generate.py` and draw them again.
- The logo has one color: dark blue `#1B1F3B` on light, white on dark.
- The public page says the same as [soaig.org](https://soaig.org) and as the README of soaig-core about what works today.

## Rules of every Soaig repository

- **Commits** follow [Conventional Commits](https://www.conventionalcommits.org/): `type: subject` or `type(scope): subject`, 72 characters at most. Types: feat, fix, docs, test, refactor, perf, build, ci, chore. One subject for each commit.
- **Branches**: `main` only changes through a pull request whose checks pass. Never force push to it.
- **One issue for each branch**: open an issue in the repository first, or take an open one, then name the branch `type/issue-description`, with the types of the commits, in lowercase: `feat/123-short-description`. A name given by a tool, such as `claude/…`, is not one: create the right branch before the first push. The pull request says `Closes #123`. A change in several repositories has an issue and a branch in each.
- **Hooks**: run `lefthook install` once. Do not bypass them with `--no-verify`.
- **Clean code**: small functions with one purpose, names that explain, no dead code. A comment says why, not what.
- **Tests** come with the code, and a bug fix comes with a test that fails without it.
- **Minimalism**: prefer less code, and add a dependency only when there is no reasonable way without it.
- **Security**: never commit a secret, not even for tests. Certificates and development tokens are generated on the machine, and [gitleaks](https://github.com/gitleaks/gitleaks) checks every commit. GitHub Actions are pinned by commit SHA, with the smallest permissions.
- **Documentation** is in simple English, changes with the code, and never announces what does not exist or a number that was not measured.
- **License**: Apache 2.0. Do not add code under an incompatible one.
