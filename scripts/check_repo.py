#!/usr/bin/env python3
"""Repository checks for hitechcloud-kiro.

1. power/plugin.json and power/mcp.json validate against the official Agent Plugins JSON Schemas
   (downloaded from agent-plugins.org; pass --offline to skip), and plugin.json has the fields Kiro
   requires for a power ($schema, name, version, description, author.name, keywords).
2. The steering file has frontmatter; the power instructions exist.
3. Kiro CLI agent and MCP examples use the documented keys; Amazon Q mcp.json parses.
4. Relative Markdown links resolve.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POWER = ROOT / "power"
MCP_URL = "https://mcp.hitechcloud.vn/mcp"
AGENT_KEYS = {
    "$schema", "name", "description", "prompt", "mcpServers", "tools", "toolAliases", "allowedTools",
    "toolsSettings", "permissions", "resources", "hooks", "includeMcpJson", "useLegacyMcpJson", "model",
}  # fmt: skip
REMOTE_KEYS = {"type", "url", "headers", "oauth", "oauthScopes", "disabled", "timeout", "autoApprove", "disabledTools"}
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        fail(f"{path.relative_to(ROOT)}: invalid JSON ({err})")
        return None


def schema_validate(doc: dict, path: Path) -> None:
    url = doc.get("$schema", "")
    if not url.startswith("https://agent-plugins.org/schemas/"):
        fail(f"{path.relative_to(ROOT)}: $schema must be an Agent Plugins schema URL")
        return
    import jsonschema  # type: ignore[import-untyped]

    with urllib.request.urlopen(url, timeout=30) as resp:
        schema = json.load(resp)
    for err in jsonschema.Draft202012Validator(schema).iter_errors(doc):
        fail(f"{path.relative_to(ROOT)}: {'/'.join(map(str, err.path)) or '<root>'}: {err.message}")


def check_power(offline: bool) -> None:
    manifest = load(POWER / "plugin.json")
    mcp = load(POWER / "mcp.json")
    version = (ROOT / "VERSION").read_text().strip()
    if manifest:
        if not offline:
            schema_validate(manifest, POWER / "plugin.json")
        for key in ("$schema", "name", "version", "description", "keywords"):
            if not manifest.get(key):
                fail(f"power/plugin.json: Kiro requires '{key}'")
        if not manifest.get("author", {}).get("name"):
            fail("power/plugin.json: Kiro requires author.name")
        if manifest.get("version") != version:
            fail(f"power/plugin.json version {manifest.get('version')} != VERSION {version}")
    if mcp:
        if not offline:
            schema_validate(mcp, POWER / "mcp.json")
        server = mcp.get("mcpServers", {}).get("hitechcloud", {})
        if server.get("url") != MCP_URL or server.get("type") != "streamable-http":
            fail("power/mcp.json: hitechcloud must be a streamable-http server at " + MCP_URL)
        if "headers" in server:
            fail("power/mcp.json: the power uses OAuth; never ship headers or tokens")
    if not (POWER / "dev.kiro" / "INSTRUCTIONS.md").is_file():
        fail("power/dev.kiro/INSTRUCTIONS.md is missing")
    steering = list((POWER / "dev.kiro" / "steering").glob("*.md"))
    if not steering:
        fail("power/dev.kiro/steering has no steering files")
    for md in steering:
        text = md.read_text(encoding="utf-8")
        if not text.startswith("---\n") or "inclusion:" not in text.split("---", 2)[1]:
            fail(f"{md.relative_to(ROOT)}: steering needs frontmatter with 'inclusion'")
        if "confirm: true" not in text:
            fail(f"{md.relative_to(ROOT)}: must carry the confirmation rule")
    if not any((POWER / "skills").glob("*/SKILL.md")):
        fail("power has no skills")


def check_remote(server: dict, where: str) -> None:
    unknown = set(server) - REMOTE_KEYS
    if unknown:
        fail(f"{where}: unknown keys {sorted(unknown)}")
    if server.get("url") != MCP_URL:
        fail(f"{where}: url must be {MCP_URL}")
    for value in server.get("headers", {}).values():
        if "hbuat_" in value and "${" not in value:
            fail(f"{where}: put tokens in environment variables, not in the file")


def check_cli() -> None:
    for agent_path in sorted((ROOT / "kiro-cli" / "agents").glob("*.json")):
        agent = load(agent_path)
        if not agent:
            continue
        where = str(agent_path.relative_to(ROOT))
        unknown = set(agent) - AGENT_KEYS
        if unknown:
            fail(f"{where}: unknown agent keys {sorted(unknown)}")
        for key in ("name", "description", "prompt", "tools"):
            if not agent.get(key):
                fail(f"{where}: '{key}' is required")
        for name, server in agent.get("mcpServers", {}).items():
            check_remote(server, f"{where} mcpServers.{name}")
        for tool in agent.get("tools", []):
            if tool in ("*", "@hitechcloud") or tool in ("write", "shell"):
                fail(f"{where}: reviewer must stay read-only (found tool '{tool}')")
        if "confirm: true" not in agent.get("prompt", ""):
            fail(f"{where}: prompt must carry the confirmation rule")
    for path in sorted((ROOT / "kiro-cli").glob("mcp*.json")):
        doc = load(path)
        if doc:
            check_remote(doc.get("mcpServers", {}).get("hitechcloud", {}), str(path.relative_to(ROOT)))
    q = load(ROOT / "amazon-q" / "mcp.json")
    if q and q.get("mcpServers", {}).get("hitechcloud", {}).get("type") != "http":
        fail("amazon-q/mcp.json: Amazon Q remote servers use type http")


def check_links() -> None:
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts or "skills" in md.parts:
            continue
        for target in LINK_RE.findall(md.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if not (md.parent / target.split("#")[0]).exists():
                fail(f"{md.relative_to(ROOT)}: broken link {target}")


def main() -> int:
    check_power("--offline" in sys.argv)
    check_cli()
    check_links()
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    if errors:
        return 1
    print("All repository checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
