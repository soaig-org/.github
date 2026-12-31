<p align="center">
  <a href="https://soaig.org"><img src="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/banner.svg" width="100%" alt="Soaig. All your APIs. One door. The minimalist API Gateway + APP Gateway + AI Gateway + WAF"></a>
</p>

<p align="center">
  <a href="https://soaig.org/getting-started/"><img src="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/button-start.svg" height="40" alt="Get started"></a>&nbsp;
  <a href="https://soaig.org/docs/"><img src="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/button-docs.svg" height="40" alt="Documentation"></a>&nbsp;
  <a href="https://discord.gg/WNWESv4jex"><img src="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/button-discord.svg" height="40" alt="Discord"></a>
</p>

<p align="center">
  <strong>Soaig is the minimalist API Gateway + APP Gateway + AI Gateway + WAF.</strong><br>
  First an API gateway that keeps its promises, with a web application firewall inside, then the same rules for your AI agents.<br>
  <sub>Version 0.12 to try, not ready for production before 1.0.</sub>
</p>

<br>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/one-door-dark.svg">
    <img src="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/one-door-light.svg" width="100%" alt="Web apps, mobile apps, partners and AI agents reach your APIs and your LLM providers through Soaig, which checks identity and rights, stops attacks, applies quotas and measures the traffic. Planned: your existing MCP servers.">
  </picture>
</p>

## Why Soaig

<table>
  <tr>
    <td colspan="2" valign="top"><strong>A web application firewall inside</strong><br>It recognizes attacks such as SQL injections and scripts with the rules of the OWASP Core Rule Set, run by an engine in Rust. Start by detecting, then block. <a href="https://soaig.org/waf/">See how it works</a>.</td>
  </tr>
  <tr>
    <td colspan="2" valign="top"><strong>Secure by design, encryption first</strong><br>Between the gateways and the control plane, encryption is always on: TLS 1.3, a certificate on both sides, a signed configuration. The exchange of the keys is already made to resist quantum computers, with recent clients. <a href="https://soaig.org/security/">See how Soaig is protected</a>.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><strong>Small and fast</strong><br>A marmoset, not a gorilla. Requests are served from memory, without any call to a database.</td>
    <td width="50%" valign="top"><strong>Stable by design</strong><br>Gateways keep serving their last configuration when the control plane is down.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Proven foundations</strong><br>NGINX and OpenResty underneath, Lua plugins on top.</td>
    <td valign="top"><strong>API first</strong><br>Every setting goes through a documented REST API, or a YAML file kept in Git.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Fully open source</strong><br>Gateway, control plane, plugins and portal under Apache 2.0. No enterprise-only core.</td>
    <td valign="top"><strong>Ready for AI agents</strong><br>Turn an API into tools for agents over MCP. Call LLM providers with a token budget for each consumer.</td>
  </tr>
</table>

## Try it

Docker is the only requirement.

```bash
git clone https://github.com/soaig-org/soaig-core
cd soaig-core
./start.sh
```

## How it works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/architecture-dark.svg">
    <img src="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/architecture-light.svg" width="100%" alt="Clients reach your APIs through the gateways, built on OpenResty and Lua, without a database. The control plane, in Go with PostgreSQL, sends them signed snapshots of the configuration over mTLS.">
  </picture>
</p>

For a small setup, one gateway container and one YAML file are enough. The images are on the registry of GitHub: [`soaig-gateway`](https://github.com/soaig-org/soaig-core/pkgs/container/soaig-gateway) and [`soaig-control-plane`](https://github.com/soaig-org/soaig-core/pkgs/container/soaig-control-plane). [Read the architecture](https://soaig.org/architecture/).

## Roadmap

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/roadmap-dark.svg">
    <img src="https://raw.githubusercontent.com/soaig-org/.github/main/assets/profile/roadmap-light.svg" width="100%" alt="Gateway and portal v0.2: done. AI gateway v0.3: done. WAF v0.4: done. Protection and costs v0.5: done. Marketplace v0.6: done. Teams and budgets v0.7: done. Certificates and Kubernetes v0.8: done. Integrations v0.9: done. Keys and HTTPS v0.10: done. Mutual TLS and request validation v0.11: done. Lighter image v0.12: done. Version 1.0: next.">
  </picture>
</p>

[See what each step contains](https://soaig.org/roadmap/).

## Repositories

| Repository | What it is |
| --- | --- |
| [**soaig-core**](https://github.com/soaig-org/soaig-core) | Gateway, control plane, command line and the essential plugins |
| [**soaig-marketplace**](https://github.com/soaig-org/soaig-marketplace) | The other official plugins, and the catalog that the portal installs them from |
| [**soaig-plugin-template**](https://github.com/soaig-org/soaig-plugin-template) | Start here to write a plugin |
| [**soaig-docs**](https://github.com/soaig-org/soaig-docs) | Website and documentation |
| [**soaig-portal**](https://github.com/soaig-org/soaig-portal) | Admin portal, shipped in the control plane |
| [**soaig-charts**](https://github.com/soaig-org/soaig-charts) | Helm chart, to install Soaig on Kubernetes |
| [**soaig-demo**](https://github.com/soaig-org/soaig-demo) | Public demonstration, online on [demo.soaig.org](https://demo.soaig.org) |
| [**soaig-bench**](https://github.com/soaig-org/soaig-bench) | Scripts that measure Soaig and compare it with other gateways |

## Join in

This is the best time to shape Soaig. Come and talk on [Discord](https://discord.gg/WNWESv4jex), [open an issue](https://github.com/soaig-org/soaig-core/issues) or read the [contribution guide](https://github.com/soaig-org/.github/blob/main/CONTRIBUTING.md). Vulnerabilities go through the [security policy](https://github.com/soaig-org/.github/blob/main/SECURITY.md). You can also [sponsor the work](https://github.com/sponsors/ltoinel).
