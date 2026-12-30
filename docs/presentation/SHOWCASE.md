<p align="center"><img src="images/banner-en.png" alt="HiTechCloud for Kiro and Amazon Q"></p>

# HiTechCloud for Kiro and Amazon Q: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

A Kiro power that opens your HiTechCloud account to the agent, read scopes first.

Download: [PowerPoint](hitechcloud-kiro-en.pptx) · [PDF](hitechcloud-kiro-en.pdf)

## Why use a power

| Before | With this project |
| --- | --- |
| Every tool is loaded in every session | Keywords activate the power only when it is relevant |
| Kiro asks for scopes the server does not issue | oauthScopes is already set to the read scopes |
| A review agent could change something by accident | The reviewer only has file reads and read-only tools |

## What is included

<img src="images/features-en.png" alt="Power hitechcloud; Reviewer agent; MCP configurations; Amazon Q config">

## How it works in Kiro

<img src="images/flow-en.png" alt="Install the power → Sign in → Mention your task → Review and approve">

## What is in the repository

| Part | What it does |
| --- | --- |
| power/ | plugin.json, mcp.json, dev.kiro/ and skills/ |
| kiro-cli/agents/ | The read-only reviewer agent |
| kiro-cli/*.json | MCP examples with OAuth or a token |
| amazon-q/ | mcp.json for the Amazon Q Developer IDE plugin |
| scripts/install.sh | Installs the power and copies the agent |

## Get started

1. Import power/ from GitHub, or run install.sh
2. Authenticate hitechcloud with HiTechCloud ID
3. Ask the reviewer agent for an account overview
4. Add manage scopes only when a task needs them

```bash
git clone https://github.com/hitechcloudvn/hitechcloud-kiro
sh hitechcloud-kiro/scripts/install.sh

# read-only account reviewer
kiro-cli chat --agent hitechcloud-reviewer

# only the MCP server
kiro-cli mcp add --name hitechcloud \
  --url https://mcp.hitechcloud.vn/mcp
```

## Good to know

- **Read scopes by default.** Add services:manage, dns:manage or billing:pay yourself when needed
- **Amazon Q is ending.** AWS stops supporting the IDE plugins on 30 April 2027; plan the move to Kiro
- **Agent file checked by fields.** kiro-cli agent validate needs a signed-in session, so CI does not run it

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-kiro-en.pdf)
