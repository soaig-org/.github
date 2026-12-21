<p align="center">
  <a href="https://soaig.org">
    <picture>
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/hero-mobile.svg">
      <img src="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/hero.svg" width="100%" alt="Soaig, the minimalist, open source AI gateway. All your APIs. One door.">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://soaig.org/getting-started/"><strong>Get started</strong></a> &nbsp;·&nbsp;
  <a href="https://soaig.org">Website</a> &nbsp;·&nbsp;
  <a href="https://soaig.org/docs/">Documentation</a> &nbsp;·&nbsp;
  <a href="https://soaig.org/roadmap/">Roadmap</a> &nbsp;·&nbsp;
  <a href="https://discord.gg/WNWESv4jex">Discord</a>
</p>

Soaig puts authentication, quotas and metrics in front of all your APIs, once, instead of in every service. First an API gateway that keeps its promises, then the same rules for your AI agents.

> [!NOTE]
> Soaig is in development and not ready for production. No version is released yet, so this is the best time to shape it.

## Try it

Docker is the only requirement. One script starts Soaig next to a test API that already has its key, its quota and its metrics.

```bash
git clone https://github.com/soaig-org/soaig-core
cd soaig-core && ./start.sh
curl -H 'X-API-Key: demo-key-do-not-use-in-production' http://localhost:8000/orders/42
```

## Why Soaig

- **No database on the path of a request.** Gateways answer from memory. If the control plane stops, your APIs keep going.
- **Small to start.** One container and one YAML file are enough. Add the control plane when you need it.
- **API first.** Every setting goes through a documented REST API, or a file kept in Git.
- **Built on NGINX and OpenResty.** Each check is a Lua plugin: API keys, JWT, rate limiting, CORS, OpenTelemetry and [more](https://soaig.org/plugins/).
- **Open source, all of it.** Apache 2.0, no paid edition.

## How it works

```mermaid
flowchart LR
  admin["CLI, Git, scripts"] -->|REST| cp["Control plane<br/>Go"]
  cp --> db[("PostgreSQL")]
  cp -->|signed snapshots over mTLS| gw["Gateways<br/>OpenResty + Lua"]
  clients["Your clients"] -->|HTTP| gw --> apis["Your APIs"]
```

The control plane checks the configuration, signs it and sends it to the gateways. They apply it within seconds, without dropping requests. More in the [architecture](https://soaig.org/architecture/).

## What comes next

| Phase | Content | Status |
| --- | --- | --- |
| **Gateway v0.1** | Gateway, control plane, Admin API, essential plugins | In progress |
| **Portal v1.0** | Admin portal, users and roles, WAF, marketplace, Helm chart | Planned |
| **AI gateway** | Your REST APIs as MCP servers, MCP proxy, LLM gateway with budgets | Planned |

## Repositories

| Repository | What you will find |
| --- | --- |
| [**soaig-core**](https://github.com/soaig-org/soaig-core) | Gateway, control plane, command line and official plugins |
| [**soaig-plugin-template**](https://github.com/soaig-org/soaig-plugin-template) | The starting point to write your own plugin |
| [**soaig-docs**](https://github.com/soaig-org/soaig-docs) | Source of [soaig.org](https://soaig.org), in English and French |
| [**soaig-portal**](https://github.com/soaig-org/soaig-portal) | Admin portal, not started yet |

## Join in

Tell us what is missing on [Discord](https://discord.gg/WNWESv4jex) or in an [issue](https://github.com/soaig-org/soaig-core/issues). To send code, read the [contribution guide](https://github.com/soaig-org/.github/blob/main/CONTRIBUTING.md). To report a vulnerability, follow the [security policy](https://github.com/soaig-org/.github/blob/main/SECURITY.md). To support the work, [become a sponsor](https://github.com/sponsors/ltoinel).

<p align="center"><sub>A marmoset, not a gorilla.</sub></p>
