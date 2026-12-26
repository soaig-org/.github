# Governance

How Soaig is run, in every repository of [soaig-org](https://github.com/soaig-org). The project is young and has one maintainer today, so these rules are short. They are written for the day when there are several.

## Roles

- **Users** run Soaig. They report problems and say what they need.
- **Contributors** open issues and pull requests, under the [contribution guide](CONTRIBUTING.md). Nobody needs a permission to start.
- **Maintainers** review and merge the changes, publish the versions, answer the reports of vulnerabilities and apply the [code of conduct](CODE_OF_CONDUCT.md). [MAINTAINERS.md](MAINTAINERS.md) lists them.

A maintainer speaks for the project, not for an employer. No company has a reserved seat or a veto.

## Decisions

- **In public**: changes are discussed in the issues and the pull requests. Only the vulnerabilities, under the [security policy](SECURITY.md), and the reports about the behavior of a person stay private.
- **Ordinary changes** go through a pull request whose checks pass, merged by a maintainer.
- **Architecture** decisions are written in [`docs/adr`](https://github.com/soaig-org/soaig-core/tree/main/docs/adr), with their reasons. Changing one takes a new record.
- **The direction** of the project is the [roadmap](https://soaig.org/roadmap/). Open an issue to propose something else.

Maintainers look for an agreement first. Without one, they vote in the issue, one voice each, and the majority of all the maintainers wins. With a tie, nothing changes. As long as there is one maintainer, this person decides, and gives the reason in the issue.

## Become a maintainer

Contribute for some months, with changes that needed little correction, reviews or answers that helped others. Then ask, or let a maintainer propose you, in an issue of this repository. The majority of the maintainers accepts. The employer does not count, but maintainers from several organizations are better for the project.

## Leave

A maintainer can leave at any time, by changing [MAINTAINERS.md](MAINTAINERS.md). After six months without activity, or for a serious breach of the code of conduct, the majority of the other maintainers can remove one. In both cases, the accesses are closed.

## Change these rules

With a pull request on this file, open for a week at least, that the majority of the maintainers approves.
