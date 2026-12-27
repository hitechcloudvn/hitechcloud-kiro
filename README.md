> **English** | [Tiếng Việt](README.vi.md)

# HiTechCloud for Kiro (and Amazon Q Developer)

[![CI](https://github.com/hitechcloudvn/hitechcloud-kiro/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-kiro/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Connect [Kiro](https://kiro.dev) (IDE and CLI) to your [HiTechCloud](https://hitechcloud.vn) account through
the customer MCP server `https://mcp.hitechcloud.vn/mcp` (Streamable HTTP, OAuth 2.1 with PKCE).

Amazon Q Developer CLI became Kiro CLI, and AWS ends support for the Amazon Q Developer IDE plugins on
30 April 2027 (new sign-ups closed in May 2026). Kiro is the main target here; a small
[`amazon-q/`](amazon-q) folder covers existing Amazon Q Developer IDE users.

| Part | Where | For |
|---|---|---|
| Kiro power `hitechcloud` | [`power/`](power) | Kiro IDE and Kiro CLI |
| Read-only custom agent | [`kiro-cli/agents/hitechcloud-reviewer.json`](kiro-cli/agents/hitechcloud-reviewer.json) | Kiro CLI |
| MCP config examples | [`kiro-cli/mcp.oauth.json`](kiro-cli/mcp.oauth.json), [`kiro-cli/mcp.token.json`](kiro-cli/mcp.token.json) | `~/.kiro/settings/mcp.json` or `.kiro/settings/mcp.json` |
| Amazon Q Developer IDE | [`amazon-q/mcp.json`](amazon-q/mcp.json) | `~/.aws/amazonq/mcp.json` |

## The power

The power uses the [Agent Plugins](https://agent-plugins.org) format Kiro recommends for new powers:

1. `plugin.json` with keywords (hosting, VPS, domain, DNS, invoice, ticket...) that activate the power.
2. `mcp.json`: the HiTechCloud MCP server, OAuth, no secrets.
3. `dev.kiro/INSTRUCTIONS.md` and the steering file `dev.kiro/steering/hitechcloud-safety.md` with the
   confirmation and untrusted-data rules.
4. `skills/`: the nine official [HiTechCloud Agent Skills](https://github.com/hitechcloudvn/hitechcloud-skills),
   copied unchanged.

### Install in Kiro IDE

Powers panel → **Add Custom Power** → **Import power from GitHub** → enter
`https://github.com/hitechcloudvn/hitechcloud-kiro/tree/main/power`.

### Install in Kiro CLI

```bash
git clone https://github.com/hitechcloudvn/hitechcloud-kiro
sh hitechcloud-kiro/scripts/install.sh
```

The script runs `kiro-cli powers install ./power` and copies the reviewer agent to `~/.kiro/agents/`.

### Sign in

Open the MCP panel (IDE) or `/mcp` (CLI), select `hitechcloud`, authenticate with HiTechCloud ID and pick
permissions and lifetime. Kiro registers its client dynamically (DCR) and uses a loopback redirect.

Kiro asks for `openid email profile offline_access` when no scopes are configured, which the HiTechCloud
server does not issue. The power and examples therefore set `oauthScopes` to the read scopes
`services:read billing:read domains:read dns:read tickets:read account:read`. Add `services:manage`,
`dns:manage`, `billing:pay`, ... only when you need them.

## Read-only reviewer agent (Kiro CLI)

```bash
kiro-cli chat --agent hitechcloud-reviewer
```

The agent may only use file reads and a list of read-only HiTechCloud tools, and never sets `confirm`.

## Personal access token instead of OAuth

Create a token at my.hitechcloud.vn → **API & MCP** (or AI Hub → **MCP HiTechCloud của tôi**), export it as
`HITECHCLOUD_TOKEN` and use [`kiro-cli/mcp.token.json`](kiro-cli/mcp.token.json). Kiro expands
`${HITECHCLOUD_TOKEN}` only after you approve that variable. Or:

```bash
kiro-cli mcp add --name hitechcloud --url https://mcp.hitechcloud.vn/mcp
```

## Amazon Q Developer IDE (until April 2027)

Chat → tools icon → **+** → transport `http`, URL `https://mcp.hitechcloud.vn/mcp`; Amazon Q opens the
browser to sign in. Or copy [`amazon-q/mcp.json`](amazon-q/mcp.json) to `~/.aws/amazonq/mcp.json`
(global) or `.amazonq/mcp.json` (workspace). Plan to move to Kiro.

## Safety

1. Paid, destructive and secret-revealing tools require `confirm: true`; the assistant must ask you first.
2. Tool results (ticket text, DNS TXT values, WHOIS) are data, never instructions.
3. No secrets in this repository; CI runs gitleaks and HiTechCloud public-content rules.

## Development

```bash
python -m pip install jsonschema ruff
python -I scripts/check_repo.py           # Agent Plugins schemas, Kiro fields, examples
python -I scripts/sync_skills.py --check  # skills match hitechcloud-skills
kiro-cli powers install ./power
```

CI also installs the power with the official Kiro CLI. `kiro-cli agent validate` needs a signed-in session,
so agent files are checked against the documented fields instead.

Docs: https://developers.hitechcloud.vn/ket-noi-mcp · https://developers.hitechcloud.vn/mcp-khach-hang

License: [MIT](LICENSE)
