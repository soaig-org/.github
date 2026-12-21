<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/soaig-org/.github/main/assets/soaig-logo-dark.svg">
    <img src="https://raw.githubusercontent.com/soaig-org/.github/main/assets/soaig-logo.svg" width="140" alt="Soaig, the marmoset">
  </picture>
</p>

<h1 align="center">Soaig</h1>

<p align="center">
  <strong>The minimalist, AI-native gateway. Open source.</strong><br>
  Manage your APIs. Open them to agents. Keep control of both.
</p>

<p align="center">
  <em>Soaig stands for “So AI Gateway”.</em>
</p>

<p align="center">
  <a href="https://github.com/soaig-org/soaig-core">Source</a> ·
  <a href="https://github.com/soaig-org/soaig-core/issues">Issues</a> ·
  <a href="https://github.com/soaig-org/.github/blob/main/CONTRIBUTING.md">Contribute</a> ·
  <a href="https://discord.gg/WNWESv4jex">Discord</a> ·
  <a href="https://github.com/sponsors/ltoinel">Sponsor</a>
</p>

---

## Why Soaig

Your APIs already have authentication, quotas and logs. AI agents should go through the same door, not around it.

- 🐒 **Small and fast.** A marmoset, not a gorilla. Requests are served from memory: no database and no control plane call on the way.
- 🧱 **Proven foundations.** NGINX and OpenResty underneath, Lua plugins on top, in the spirit of Kong.
- 🔌 **API first.** Every setting goes through a documented REST API, or a YAML file kept in Git.
- 🛟 **Stable by design.** Gateways keep serving their last configuration when the control plane is down.
- 🔓 **Fully open source.** Gateway, control plane, plugins and portal under Apache 2.0. No enterprise-only core.
- 🤖 **AI ready, next on the roadmap.** Turn a managed API into an MCP server, with the same keys, quotas and logs.

## How it works

```
        CLI, Git or    ──►  Control plane  ──►  Gateways        ──►  Your APIs
        admin portal        REST API (Go)       OpenResty + Lua
                            PostgreSQL          no database
```

Gateways receive signed configuration snapshots over mTLS. For a small setup, one gateway container and one YAML file are enough.

## Try it

```bash
git clone https://github.com/soaig-org/soaig-core
cd soaig-core
./start.sh
```

Docker is the only requirement.

## Repositories

| Repository | What it is |
| --- | --- |
| [soaig-core](https://github.com/soaig-org/soaig-core) | Gateway, control plane, command line and official plugins |
| [soaig-plugin-template](https://github.com/soaig-org/soaig-plugin-template) | Start here to write a plugin |
| [soaig-docs](https://github.com/soaig-org/soaig-docs) | Website and documentation |
| [soaig-portal](https://github.com/soaig-org/soaig-portal) | Admin portal, not started yet |

## Project status

Soaig is in early development and not ready for production. This is the best time to shape it.

| Step | Content |
| --- | --- |
| **Now** | Gateway, plugin engine, Admin API, configuration sync |
| **v1.0** | Admin portal, access control, audit log, Helm chart, plugin marketplace, WAF |
| **Then** | MCP servers from your APIs, LLM proxy with budgets and quotas |

## Join in

Come and talk on [Discord](https://discord.gg/WNWESv4jex). Issues, ideas and pull requests are welcome: read the [contribution guide](https://github.com/soaig-org/.github/blob/main/CONTRIBUTING.md). To report a vulnerability, follow the [security policy](https://github.com/soaig-org/.github/blob/main/SECURITY.md). To support the work, [become a sponsor](https://github.com/sponsors/ltoinel).
