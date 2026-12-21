# Security policy

## Report a vulnerability

Please do not open a public issue. Use GitHub's private reporting on the repository concerned: **Security** tab, then **Report a vulnerability**. For the gateway and the control plane, use [this form](https://github.com/soaig-org/soaig-core/security/advisories/new).

Include the version or commit, the configuration needed to reproduce, and the impact you see. A minimal reproduction helps more than anything else.

## What to expect

Soaig is a young project maintained by a small team. These are goals, not contractual commitments:

| Step | Goal |
| --- | --- |
| First answer | 3 working days |
| Assessment of the severity | 10 working days |
| Fix for a critical or high severity issue | 30 days |

We agree on a disclosure date with you, publish an advisory with the fix, and credit you unless you prefer otherwise.

## Supported versions

Until version 1.0, only the latest release and the `main` branch receive security fixes.

## Scope

In scope: the gateway, `soaig-agent`, the control plane, `soaigctl`, the official plugins, the published images and the workflows of this organization.

Known limit: Lua plugins run inside the gateway process and are not isolated from each other. A third-party plugin is trusted code. Its behavior is not a vulnerability of Soaig, but a way to load a plugin that the operator did not allow is.
