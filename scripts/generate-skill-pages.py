#!/usr/bin/env python3
"""
Generate static skill detail pages at docs/skill/{slug}.html.
Each page has unique meta tags for SEO and renders the full skill detail.
On the skills.html page, these load as modals via JS interception.

Also writes docs/sitemap.xml and docs/llms.txt from the same catalog so the
three never drift apart.

Usage:
    python3 scripts/generate-skill-pages.py
"""

import json
import os
import re
from pathlib import Path

DOCS_DIR = Path(__file__).parent.parent / "docs"
SKILLS_DIR = Path(__file__).parent.parent / "skills"
CATALOG_PATH = DOCS_DIR / "catalog.json"
OUTPUT_DIR = DOCS_DIR / "skill"

GA4_ID = os.environ.get("GA4_ID", "")
BASE_URL = "https://dgtldept.github.io/claude-marketing"
REPO_URL = "https://github.com/dgtldept/claude-marketing"


def extract_skill_body(slug: str) -> str:
    """Extract the markdown body after frontmatter, skip title and install section."""
    skill_md = SKILLS_DIR / slug / "SKILL.md"
    if not skill_md.exists():
        return ""

    content = skill_md.read_text()
    # Strip frontmatter
    body = re.sub(r"^---\n.*?\n---\n*", "", content, flags=re.DOTALL)
    # Skip H1 title
    body = re.sub(r"^#[^#].*\n*", "", body)
    # Drop the generated install block (the page has its own install box).
    # Keep any hand-written setup steps that follow it, under a Setup heading.
    body = re.sub(
        r"^## Install\n+<!-- landing:start.*?<!-- landing:end -->\n*(?=(## |\Z))",
        "", body, flags=re.DOTALL | re.MULTILINE)
    body = re.sub(
        r"^## Install\n+<!-- landing:start.*?<!-- landing:end -->\n*",
        "## Setup\n\n", body, flags=re.DOTALL | re.MULTILINE)
    return body.strip()


def _render_inline(text: str) -> str:
    """Escape and apply inline markdown (bold, italic) for non-code content."""
    text = escape_html(text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
    return text


def _is_table_row(line: str) -> bool:
    s = line.strip()
    return s.startswith("|") and s.endswith("|") and s.count("|") >= 2


def _is_table_separator(line: str) -> bool:
    s = line.strip()
    if not (s.startswith("|") and s.endswith("|")):
        return False
    cells = [c.strip() for c in s.strip("|").split("|")]
    if not cells:
        return False
    return all(re.match(r"^:?-+:?$", c) for c in cells if c)


def _parse_table_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def md_to_html_simple(md: str) -> str:
    """Minimal markdown to HTML conversion for skill body content."""
    lines = md.split("\n")
    html_lines = []
    in_list = False
    in_code = False
    code_block = []

    i = 0
    while i < len(lines):
        line = lines[i]

        # Code blocks
        if line.startswith("```"):
            if in_code:
                html_lines.append('<pre><code>' + escape_html('\n'.join(code_block)) + '</code></pre>')
                code_block = []
                in_code = False
            else:
                if in_list:
                    html_lines.append("</ul>")
                    in_list = False
                in_code = True
            i += 1
            continue

        if in_code:
            code_block.append(line)
            i += 1
            continue

        # Tables: header row followed by separator row, then body rows
        if _is_table_row(line) and i + 1 < len(lines) and _is_table_separator(lines[i + 1]):
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            header_cells = _parse_table_row(line)
            i += 2  # skip header + separator
            body_rows = []
            while i < len(lines) and _is_table_row(lines[i]):
                body_rows.append(_parse_table_row(lines[i]))
                i += 1
            thead = "<tr>" + "".join(f"<th>{_render_inline(c)}</th>" for c in header_cells) + "</tr>"
            tbody = "".join(
                "<tr>" + "".join(f"<td>{_render_inline(c)}</td>" for c in row) + "</tr>"
                for row in body_rows
            )
            html_lines.append(f"<table><thead>{thead}</thead><tbody>{tbody}</tbody></table>")
            continue

        # Headers
        if line.startswith("### "):
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            html_lines.append(f'<h3>{escape_html(line[4:])}</h3>')
            i += 1
            continue
        if line.startswith("## "):
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            html_lines.append(f'<h2>{escape_html(line[3:])}</h2>')
            i += 1
            continue

        # List items
        if line.startswith("- "):
            if not in_list:
                html_lines.append("<ul>")
                in_list = True
            html_lines.append(f"<li>{_render_inline(line[2:])}</li>")
            i += 1
            continue

        # Blockquotes
        if line.startswith("> "):
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            html_lines.append(f'<blockquote>{_render_inline(line[2:])}</blockquote>')
            i += 1
            continue

        # Empty line
        if not line.strip():
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            i += 1
            continue

        # Paragraph
        if in_list:
            html_lines.append("</ul>")
            in_list = False
        html_lines.append(f"<p>{_render_inline(line)}</p>")
        i += 1

    if in_list:
        html_lines.append("</ul>")
    if in_code:
        html_lines.append('<pre><code>' + escape_html('\n'.join(code_block)) + '</code></pre>')

    return "\n".join(html_lines)


def escape_html(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def generate_page(skill: dict) -> str:
    slug = skill["slug"]
    name = skill["name"]
    desc = skill["description"]
    category = skill.get("category_label", skill.get("category", ""))
    tested = skill.get("tested", "")
    tested_with = skill.get("tested_with", "")
    install = skill["install_command"]  # set by collect-metadata.py; no fallback, so a stale catalog fails loudly
    capabilities = skill.get("capabilities", [])

    # Get the full skill body
    body_md = extract_skill_body(slug)
    body_html = md_to_html_simple(body_md) if body_md else ""

    tested_line = ""
    if tested:
        tested_line = f"Tested {tested}"
        if tested_with:
            tested_line += f" &middot; {escape_html(tested_with)}"

    caps_html = ""
    if capabilities:
        caps_items = "".join(f"<li>{escape_html(c)}</li>" for c in capabilities)
        caps_html = f'<div class="detail-capabilities"><h2>Capabilities</h2><ul>{caps_items}</ul></div>'

    source_links = f'''<div class="detail-sources">
<h2>Source Files</h2>
<div class="detail-source-links">
<a href="{REPO_URL}/tree/main/skills/{slug}/SKILL.md" target="_blank" rel="noopener">SKILL.md</a>
<a href="{REPO_URL}/tree/main/skills/{slug}/REFERENCE.md" target="_blank" rel="noopener">REFERENCE.md</a>
<a href="{REPO_URL}/tree/main/skills/{slug}/EXAMPLES.md" target="_blank" rel="noopener">EXAMPLES.md</a>
</div>
</div>'''

    return f'''<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape_html(name)} — claude-marketing</title>
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA4_ID}');
</script>
<meta name="description" content="{escape_html(desc[:160])}">
<meta property="og:title" content="{escape_html(name)} — claude-marketing">
<meta property="og:description" content="{escape_html(desc[:200])}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{escape_html(name)} — claude-marketing">
<meta name="twitter:description" content="{escape_html(desc[:200])}">
<link rel="canonical" href="{BASE_URL}/skill/{slug}.html">
<link href="https://api.fontshare.com/v2/css?f[]=switzer@300,400,500,600,700&display=swap" rel="stylesheet">
<style>
@font-face {{
  font-family: 'PP Editorial New';
  src: url('../fonts/PPEditorialNew-Ultralight.woff2') format('woff2');
  font-weight: 200;
  font-style: normal;
  font-display: swap;
}}
@font-face {{
  font-family: 'PP Editorial New';
  src: url('../fonts/PPEditorialNew-Regular.woff2') format('woff2');
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}}
@font-face {{
  font-family: 'Cartograph CF';
  src: url('../fonts/CartographCF-Regular.woff2') format('woff2');
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}}

*, *::before, *::after {{
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}}

:root {{
  --accent: #5B5F8D;
  --black: #000000;
  --white: #ffffff;
  --ease: cubic-bezier(0.215, 0.61, 0.355, 1);
}}

html {{
  background: #000000;
  color: #ffffff;
}}

body {{
  font-family: 'Switzer', -apple-system, BlinkMacSystemFont, sans-serif;
  font-size: clamp(15px, 1.1vw, 17px);
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
  max-width: 100vw;
  overflow-x: hidden;
}}

a {{ color: inherit; text-decoration: none; }}

/* ─── SITE HEADER (matches index.html / quickstart.html / skills.html) ─── */
.site-header {{
  position: fixed;
  top: 0; left: 0; right: 0;
  z-index: 1000;
  padding: 1.2rem clamp(20px, 5vw, 40px);
  display: flex;
  align-items: center;
  justify-content: space-between;
  transition: background-color 0.3s var(--ease), backdrop-filter 0.3s var(--ease);
}}
.site-header.scrolled {{
  background: rgba(0, 0, 0, 0.85);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
}}
.header-logo {{ font-weight: 600; font-size: 1rem; color: #ffffff; }}
.header-nav {{ display: flex; gap: 2.5rem; align-items: center; }}
.header-nav a {{
  font-family: 'Cartograph CF', monospace;
  font-size: 0.8rem;
  font-weight: 400;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: #ffffff;
  opacity: 0.7;
  transition: opacity 0.2s var(--ease);
}}
.header-nav a:hover {{ opacity: 1; }}
.header-github {{
  font-family: 'Cartograph CF', monospace;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  padding: 0.6rem 1.1rem;
  border: 1px solid #ffffff;
  border-radius: 45px;
  transition: background 0.2s, color 0.2s;
}}
.header-github:hover {{ background: #ffffff; color: #000000; }}
.hamburger {{ display: none; }}
.mobile-nav {{ display: none; }}

.detail-page {{
  max-width: 720px;
  margin: 0 auto;
  padding: 120px clamp(20px, 5vw, 40px) 80px;
}}

.detail-back {{
  font-family: 'Cartograph CF', monospace;
  font-size: 0.8rem;
  text-transform: uppercase;
  opacity: 0.5;
  transition: opacity 0.2s var(--ease);
  display: inline-block;
  margin-bottom: 2rem;
}}
.detail-back:hover {{ opacity: 1; }}

.detail-name {{
  font-family: 'PP Editorial New', 'Georgia', serif;
  font-size: clamp(2rem, 4vw, 3.5rem);
  font-weight: 200;
  line-height: 1.15;
  letter-spacing: -0.014em;
  margin-bottom: 0.5rem;
}}

.detail-category {{
  font-family: 'Cartograph CF', monospace;
  font-size: 0.8rem;
  text-transform: uppercase;
  opacity: 0.5;
  letter-spacing: 0.04em;
  margin-bottom: 2rem;
}}

.detail-desc {{
  font-size: 1.1rem;
  font-weight: 300;
  line-height: 1.65;
  margin-bottom: 2.5rem;
  opacity: 0.85;
}}

.detail-install {{
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 8px;
  padding: 1rem 1.25rem;
  margin-bottom: 2.5rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}}

.detail-install code {{
  font-family: 'Cartograph CF', monospace;
  font-size: 0.75rem;
  opacity: 0.6;
  flex: 1;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}}

.detail-install .copy-btn {{
  background: none;
  border: none;
  cursor: pointer;
  padding: 4px;
  opacity: 0.5;
  transition: opacity 0.2s var(--ease);
  color: #ffffff;
  flex-shrink: 0;
}}
.detail-install .copy-btn:hover {{ opacity: 0.8; }}
.detail-install .copy-btn.copied {{ opacity: 1; color: #4ade80; }}

.detail-tested {{
  font-family: 'Cartograph CF', monospace;
  font-size: 0.75rem;
  text-transform: uppercase;
  opacity: 0.4;
  margin-bottom: 2.5rem;
}}

.detail-capabilities h2,
.detail-sources h2,
.detail-body h2 {{
  font-size: 1.1rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 1rem;
  margin-top: 2.5rem;
}}

.detail-capabilities ul {{
  list-style: none;
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 2rem;
}}

.detail-capabilities li {{
  font-family: 'Cartograph CF', monospace;
  font-size: 0.75rem;
  text-transform: uppercase;
  padding: 0.4rem 0.8rem;
  border: 1px solid rgba(255,255,255,0.2);
  border-radius: 4px;
}}

.detail-source-links {{
  display: flex;
  gap: 1rem;
  margin-bottom: 2rem;
}}

.detail-source-links a {{
  font-family: 'Cartograph CF', monospace;
  font-size: 0.8rem;
  text-transform: uppercase;
  padding: 0.5rem 1rem;
  border: 1px solid #ffffff;
  border-radius: 45px;
  transition: background 0.2s var(--ease), color 0.2s var(--ease);
}}
.detail-source-links a:hover {{
  background: #ffffff;
  color: #000000;
}}

.detail-body {{
  margin-top: 2.5rem;
  border-top: 1px solid rgba(255,255,255,0.1);
  padding-top: 2rem;
}}

.detail-body h2 {{
  font-family: 'Switzer', sans-serif;
}}

.detail-body h3 {{
  font-size: 1rem;
  font-weight: 600;
  margin-top: 1.5rem;
  margin-bottom: 0.5rem;
}}

.detail-body p {{
  margin-bottom: 1rem;
  opacity: 0.85;
  line-height: 1.65;
}}

.detail-body ul {{
  margin-bottom: 1rem;
  padding-left: 1.5rem;
}}

.detail-body li {{
  margin-bottom: 0.35rem;
  opacity: 0.85;
  line-height: 1.55;
}}

.detail-body pre {{
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 8px;
  padding: 1rem;
  margin-bottom: 1rem;
  overflow-x: auto;
}}

.detail-body code {{
  font-family: 'Cartograph CF', monospace;
  font-size: 0.85rem;
}}

.detail-body blockquote {{
  border-left: 2px solid rgba(255,255,255,0.2);
  padding-left: 1rem;
  margin-bottom: 1rem;
  opacity: 0.7;
  font-style: italic;
}}

.detail-body table {{
  border-collapse: collapse;
  width: 100%;
  margin: 1.25rem 0 1.5rem;
  display: block;
  overflow-x: auto;
  font-size: 0.9rem;
}}
.detail-body thead th {{
  text-align: left;
  font-family: 'Cartograph CF', monospace;
  font-size: 0.72rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  padding: 0.65rem 0.85rem;
  border-bottom: 1px solid rgba(255,255,255,0.25);
  opacity: 0.7;
  white-space: nowrap;
}}
.detail-body tbody td {{
  padding: 0.7rem 0.85rem;
  border-bottom: 1px solid rgba(255,255,255,0.08);
  line-height: 1.55;
  vertical-align: top;
  opacity: 0.85;
}}
.detail-body tbody tr:last-child td {{ border-bottom: 0; }}

@media (max-width: 700px) {{
  .header-nav {{ display: none; }}
  .header-github {{ display: none; }}
  .hamburger {{
    display: flex;
    flex-direction: column;
    gap: 4px;
    background: none;
    border: 0;
    cursor: pointer;
    padding: 8px;
  }}
  .hamburger span {{ width: 22px; height: 1.5px; background: #ffffff; transition: transform 0.2s; }}
  .hamburger.open span:nth-child(1) {{ transform: translateY(5.5px) rotate(45deg); }}
  .hamburger.open span:nth-child(2) {{ opacity: 0; }}
  .hamburger.open span:nth-child(3) {{ transform: translateY(-5.5px) rotate(-45deg); }}
  .mobile-nav {{
    display: flex;
    position: fixed;
    top: 0; left: 0;
    width: 100vw; height: 100vh;
    background: #000000;
    z-index: 999;
    flex-direction: column;
    gap: 1.5rem;
    padding: 96px 20px 20px;
    transform: translateX(100%);
    transition: transform 0.3s var(--ease);
  }}
  .mobile-nav.open {{ transform: translateX(0); }}
  .mobile-nav a {{ font-family: 'PP Editorial New', serif; font-size: 2rem; font-weight: 200; }}

  .site-header {{ padding-left: 20px; padding-right: 20px; }}
  .detail-page {{
    padding: 100px 20px 60px;
  }}
  .detail-source-links {{
    flex-wrap: wrap;
  }}
  .detail-body table {{ font-size: 0.85rem; }}
  .detail-body thead th,
  .detail-body tbody td {{ padding: 0.55rem 0.7rem; }}
}}

@media (max-width: 390px) {{
  .site-header {{ padding-left: 16px; padding-right: 16px; }}
  .detail-page {{ padding-left: 16px; padding-right: 16px; }}
}}
</style>
</head>
<body>
<header class="site-header" id="site-header">
  <a href="../" class="header-logo">claude-marketing</a>
  <nav class="header-nav">
    <a href="../skills.html">Skills</a>
    <a href="../#capabilities">Capabilities</a>
    <a href="../#demo">Demo</a>
    <a href="../#install">Install</a>
  </nav>
  <a href="{REPO_URL}" target="_blank" rel="noopener" class="header-github">View on GitHub &#8599;</a>
  <button class="hamburger" id="hamburger" aria-label="Menu">
    <span></span><span></span><span></span>
  </button>
</header>
<nav class="mobile-nav" id="mobile-nav">
  <a href="../skills.html" onclick="closeMobileNav()">Skills</a>
  <a href="../#capabilities" onclick="closeMobileNav()">Capabilities</a>
  <a href="../#demo" onclick="closeMobileNav()">Demo</a>
  <a href="../#install" onclick="closeMobileNav()">Install</a>
  <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub &#8599;</a>
</nav>
<div class="detail-page" data-pagefind-body>
  <a href="../skills.html" class="detail-back">&larr; Back to skills</a>
  <h1 class="detail-name">{escape_html(name)}</h1>
  <div class="detail-category">{escape_html(category)}</div>
  <p class="detail-desc">{escape_html(desc)}</p>
  <div class="detail-install">
    <code>{escape_html(install)}</code>
    <button class="copy-btn" data-copy="{escape_html(install)}" title="Copy install command" onclick="copyInstall(this)">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
    </button>
  </div>
  {f'<div class="detail-tested">{tested_line}</div>' if tested_line else ''}
  {caps_html}
  {source_links}
  {f'<div class="detail-body">{body_html}</div>' if body_html else ''}
</div>
<script>
(function () {{
  var header = document.getElementById('site-header');
  if (header) {{
    var onScroll = function () {{ header.classList.toggle('scrolled', window.scrollY > 40); }};
    window.addEventListener('scroll', onScroll, {{ passive: true }});
    onScroll();
  }}
  var hamburger = document.getElementById('hamburger');
  var mobileNav = document.getElementById('mobile-nav');
  if (hamburger && mobileNav) {{
    hamburger.addEventListener('click', function () {{
      hamburger.classList.toggle('open');
      mobileNav.classList.toggle('open');
    }});
  }}
  window.closeMobileNav = function () {{
    if (hamburger) hamburger.classList.remove('open');
    if (mobileNav) mobileNav.classList.remove('open');
  }};
}})();

function copyInstall(btn) {{
  var text = btn.getAttribute('data-copy');
  navigator.clipboard.writeText(text).then(function() {{
    btn.classList.add('copied');
    btn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>';
    setTimeout(function() {{
      btn.classList.remove('copied');
      btn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>';
    }}, 2000);
  }});
}}
</script>
</body>
</html>'''


def _first_sentence(text: str) -> str:
    """First sentence of a skill description, without the trigger guidance."""
    text = text.split(" Use when")[0].strip()
    match = re.match(r"(.+?[.!?])(\s|$)", text)
    return (match.group(1) if match else text).strip()


def _last_modified(skill: dict) -> str:
    return max(skill.get("updated", ""), skill.get("tested", ""))


def write_sitemap(skills: list) -> None:
    newest = max((_last_modified(s) for s in skills), default="")
    entries = [(f"{BASE_URL}/", newest), (f"{BASE_URL}/skills.html", newest), (f"{BASE_URL}/quickstart.html", newest)]
    entries += [(f"{BASE_URL}/skill/{s['slug']}.html", _last_modified(s)) for s in sorted(skills, key=lambda s: s["slug"])]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod in entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{loc}</loc>")
        if lastmod:
            lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")
    (DOCS_DIR / "sitemap.xml").write_text("\n".join(lines) + "\n")


def write_llms_txt(catalog: dict) -> None:
    skills = catalog.get("skills", [])
    lines = [
        "# claude-marketing",
        "",
        f"> {len(skills)} open-source (MIT) Claude Code skills, 3 agents, and an n8n GA4-to-GTM pipeline for "
        "marketing teams. Each skill is a folder (SKILL.md, REFERENCE.md, EXAMPLES.md) in the Agent Skills "
        "format, covering paid media, SEO and AI search, email and lifecycle, analytics, CRO, content, strategy, "
        "reporting, vendor contracts, and repo tooling.",
        "",
        "Install in Claude Code: `/plugin marketplace add dgtldept/claude-marketing`, then "
        "`/plugin install marketing-all@claude-marketing`. Manual install: clone the repo and copy "
        "`skills/<skill>` into `~/.claude/skills/`.",
        "",
        "## Docs",
        "",
        f"- [Quickstart]({BASE_URL}/quickstart.html): install steps, tool compatibility, troubleshooting",
        f"- [Skill catalog]({BASE_URL}/skills.html): every skill by category",
        f"- [catalog.json]({BASE_URL}/catalog.json): machine-readable metadata for every skill",
        f"- [README]({REPO_URL}#readme): overview, skill packs, agents, workflows",
    ]
    for cat in catalog.get("categories", []):
        lines += ["", f"## {cat['label']}", ""]
        for skill in sorted(cat["skills"], key=lambda s: s["slug"]):
            lines.append(f"- [{skill['slug']}]({BASE_URL}/skill/{skill['slug']}.html): {_first_sentence(skill.get('description', ''))}")
    lines += ["", "## Optional", "", f"- [Changelog]({REPO_URL}/blob/main/CHANGELOG.md)", f"- [Contributing]({REPO_URL}/blob/main/CONTRIBUTING.md)"]
    (DOCS_DIR / "llms.txt").write_text("\n".join(lines) + "\n")


def main():
    with open(CATALOG_PATH) as f:
        catalog = json.load(f)

    skills = catalog.get("skills", [])
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for skill in skills:
        slug = skill["slug"]
        html = generate_page(skill)
        output_path = OUTPUT_DIR / f"{slug}.html"
        output_path.write_text(html)

    write_sitemap(skills)
    write_llms_txt(catalog)

    print(f"Generated {len(skills)} skill detail pages in docs/skill/")
    print("Generated docs/sitemap.xml and docs/llms.txt")
    for skill in skills:
        print(f"  docs/skill/{skill['slug']}.html")


if __name__ == "__main__":
    main()
