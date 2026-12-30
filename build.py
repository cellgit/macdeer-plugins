#!/usr/bin/env python3
"""几个插件的清单都从这里生成：各家要的文件名和写法不同，内容相同。改了就跑 python3 build.py。
skills/、assets/ 和 server/ 是手写、手放的，不生成。"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
VERSION = "1.0.0"
TEAM = {"name": "MacDeer", "url": "https://macdeer.com"}

PLUGINS = [
    {
        # 在用户电脑上跑，不是网上的服务；会员模板送到排版服务器
        "name": "markdown-to-pdf", "version": "2.0.0", "title": "Markdown to PDF", "site": "https://pdf.macdeer.com",
        "server": "server/server.mjs", "category": "Productivity", "capabilities": ["Read", "Write"], "color": "#1F1F1F",
        "terms": "/terms", "privacy": "/privacy",
        "short": "Turn Markdown into polished PDFs",
        "long": "97 templates for reports, invoices, contracts, papers, resumes, exams, and more. Document and Minimal run on your computer; other templates are typeset on our server, then deleted. Free, no sign-up. Needs Node.js 20 or later.",
        "description": "Typeset Markdown into polished PDFs, with 97 templates for reports, invoices, contracts, papers and resumes. Two templates run on your computer; the rest are typeset on a server in the US (or in China if that one is down), then deleted. Needs Node.js 20 or later.",
        "keywords": ["markdown", "pdf", "typesetting", "template", "invoice", "resume"],
        "prompts": ["Turn this Markdown file into a PDF", "Write this week's status report and save it as a PDF", "Make an invoice for this project with the invoice template"],
    },
]


def write(path, data):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


for p in PLUGINS:
    at, url, server = "plugins/" + p["name"], p["site"] + "/mcp", p.get("server")
    # 本机跑的，各家指插件目录的写法不同
    local = lambda root: {"command": "node", "args": ["${" + root + "}/" + server]}
    base = {
        "name": p["name"], "version": p.get("version", VERSION), "description": p["description"],
        "author": TEAM, "homepage": p["site"] + "/ai", "keywords": p["keywords"],
    }
    # 通用格式（Agent Plugins）：Codex、ChatGPT、Antigravity 读这两个
    write(at + "/plugin.json", {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", **base,
        "extensions": {"com.openai": {"interface": {
            "displayName": p["title"], "shortDescription": p["short"], "longDescription": p["long"],
            "developerName": TEAM["name"], "category": p.get("category", "Education"), "capabilities": p.get("capabilities", ["Read"]),
            "websiteURL": p["site"], "privacyPolicyURL": p["site"] + p["privacy"], "termsOfServiceURL": p["site"] + p["terms"],
            "defaultPrompt": p["prompts"], "brandColor": p.get("color", "#0E7C6B"),
            "composerIcon": "./assets/icon.png", "logo": "./assets/icon.png",
        }}},
    })
    write(at + "/mcp.json", {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {p["name"]: {"type": "stdio", **local("PLUGIN_ROOT")} if server else
                       {"type": "streamable-http", "url": url, "extensions": {"com.openai": {"auth": {"type": "none"}}}}},
    })
    # Antigravity 默认只认自己的写法，通用格式还没放开
    write(at + "/.antigravity-plugin/plugin.json", {
        "$schema": "https://antigravity.google/schemas/v1/plugin.json", **base, "displayName": p["title"], "logo": "assets/icon.png",
    })
    write(at + "/mcp_config.json", {"mcpServers": {p["name"]: local("PLUGIN_ROOT") if server else {"serverUrl": url}}})
    # Claude 读这两个
    write(at + "/.claude-plugin/plugin.json", {**base, "displayName": p["title"]})
    write(at + "/.mcp.json", {"mcpServers": {p["name"]: local("CLAUDE_PLUGIN_ROOT") if server else {"type": "http", "url": url}}})
    # Codex 会去读 Claude 的那份，却不认里面的目录变量：本机跑的要单独给它一份，目录从插件算起
    if server:
        interface = json.loads((ROOT / at / "plugin.json").read_text())["extensions"]["com.openai"]["interface"]
        write(at + "/.codex-plugin/plugin.json", {**base, "skills": "./skills/", "mcpServers": "./.codex-plugin/mcp.json", "interface": interface})
        write(at + "/.codex-plugin/mcp.json", {"mcpServers": {p["name"]: {
            # Codex 只把点了名的环境变量给它
            "command": "node", "args": ["./" + server], "cwd": ".", "tool_timeout_sec": 600, "env_vars": ["HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy", "NO_PROXY", "no_proxy"]}}})

write(".claude-plugin/marketplace.json", {
    "name": "macdeer", "owner": TEAM, "description": "AI plugins from MacDeer",
    "plugins": [{"name": p["name"], "source": "./plugins/" + p["name"], "description": p["description"], "category": p.get("category", "Education").lower()} for p in PLUGINS],
})
write(".agents/plugins/marketplace.json", {
    "name": "macdeer", "interface": {"displayName": "MacDeer"},
    "plugins": [{"name": p["name"], "source": {"source": "local", "path": "./plugins/" + p["name"]},
                 "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "category": p.get("category", "Education")} for p in PLUGINS],
})
