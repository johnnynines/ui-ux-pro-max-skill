"""Repo layout checks. Later tasks extend EXPECTED_SKILLS / EXPECTED_AGENTS."""
import re
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / ".claude" / "skills"
AGENTS = REPO / "agents"

EXPECTED_SKILLS: set[str] = {"ui-ux-pro-max", "gpui-kit", "gpui-kit-design-guides", "ui-behavior",
                         "ui-unslop", "web-ui", "desktop-ui"}
EXPECTED_AGENTS: set[str] = {"web-ui-engineer", "desktop-ui-engineer"}


def frontmatter(path: Path) -> dict[str, str]:
    m = re.match(r"---\n(.*?)\n---", path.read_text(encoding="utf-8"), re.S)
    assert m, f"no frontmatter in {path}"
    fields, key = {}, None
    for line in m.group(1).splitlines():
        kv = re.match(r"([\w-]+):\s*(.*)", line)
        if kv:
            key = kv.group(1)
            fields[key] = kv.group(2).strip().strip("\"'")
        elif key and line.strip():  # folded/continued value
            fields[key] += " " + line.strip()
    return fields


def test_skill_dirs_match_expected():
    found = {p.parent.name for p in SKILLS.glob("*/SKILL.md")}
    assert found == EXPECTED_SKILLS


def test_skill_frontmatter():
    for md in SKILLS.glob("*/SKILL.md"):
        fm = frontmatter(md)
        assert fm.get("name") == md.parent.name, md
        assert 0 < len(fm.get("description", "")) <= 1024, md


# Vendored GPUI Kit design guide links to its docs site routes, not files.
DOC_SITE_LINKS = {"./action", "./keybinding", "./style"}


def test_skill_relative_links_resolve():
    bad = []
    for root in (SKILLS, AGENTS):
        for md in root.rglob("*.md"):
            for link in re.findall(r"\]\(([^)\s]+)\)", md.read_text(encoding="utf-8")):
                if link.startswith(("http", "#", "mailto:")) or link in DOC_SITE_LINKS:
                    continue
                if not (md.parent / link.split("#")[0]).exists():
                    bad.append(f"{md.relative_to(REPO)} -> {link}")
    assert not bad, bad


def test_agent_frontmatter():
    stems = set()
    for md in AGENTS.glob("*.md"):
        fm = frontmatter(md)
        assert fm.get("name") == md.stem, md
        assert fm.get("model") == "sonnet", md
        assert fm.get("memory") == "user", md
        stems.add(md.stem)
    assert stems == EXPECTED_AGENTS


def test_no_ui_sdk_dependency():
    files = subprocess.run(["git", "ls-files"], cwd=REPO, capture_output=True,
                           text=True, check=True).stdout.splitlines()
    hits = []
    for f in files:
        if f.startswith("docs/") or f == "ATTRIBUTION.md" or not (REPO / f).is_file():
            continue
        if b"@ui-" + b"sdk/" in (REPO / f).read_bytes():
            hits.append(f)
    assert not hits, hits


UI_BEHAVIOR_PATTERNS = ["focus", "lists", "selection", "popups", "trees", "drag-and-drop",
                        "direct-manipulation", "motion", "preferences", "grids"]


def test_ui_behavior_references():
    refs = SKILLS / "ui-behavior" / "references"
    assert (refs / "testing.md").is_file()
    for name in UI_BEHAVIOR_PATTERNS:
        text = (refs / f"{name}.md").read_text(encoding="utf-8")
        for heading in ("## Keyboard", "## Focus", "## ARIA", "## Test"):
            assert re.search(rf"^{heading}\b", text, re.M), f"{name}.md lacks {heading}"


def test_web_ui_rules():
    text = (SKILLS / "web-ui" / "SKILL.md").read_text(encoding="utf-8")
    for needle in ("second component library", "docker exec", "nuxt-dev", "render gate",
                   "relative to this skill's base directory"):
        assert needle in text, needle


def test_desktop_ui_sections():
    refs = SKILLS / "desktop-ui" / "references"
    for name in ("tauri", "gpui-kit", "pyside6"):
        text = (refs / f"{name}.md").read_text(encoding="utf-8")
        m = re.search(r"^## Verify\b(.*?)(?=^## |\Z)", text, re.M | re.S)
        assert m, f"{name}.md lacks ## Verify"
        assert re.search(r"^```", m.group(1), re.M), f"{name}.md Verify has no fenced command"


def test_web_agent_commands():
    text = (AGENTS / "web-ui-engineer.md").read_text(encoding="utf-8")
    assert "python3" in text
    for banned in ("cargo", "pip install"):
        assert banned not in text, banned


def test_agents_run_unslop_before_reporting():
    for name in EXPECTED_AGENTS:
        text = (AGENTS / f"{name}.md").read_text(encoding="utf-8")
        m = re.search(r"^## Before you report\b(.*?)(?=^#|\Z)", text, re.M | re.S)
        assert m, f"{name}.md lacks ## Before you report"
        assert "ui-unslop" in m.group(1), name


def test_no_browser_fallback_documented():
    for path in (SKILLS / "web-ui" / "SKILL.md", AGENTS / "web-ui-engineer.md"):
        assert "Not verified (no browser)" in path.read_text(encoding="utf-8"), path
