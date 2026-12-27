#!/usr/bin/env python3
"""Update the merged PRs table in README.md between marker comments."""

import json
import os
import re
import subprocess
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "VanshGarg1403")
LIMIT = int(os.environ.get("MERGED_PR_LIMIT", "15"))
EXCLUDE_REPOS = {"xDarkPhoneix/Git-GitHub-Assignment"}
README_PATH = Path(__file__).resolve().parents[2] / "README.md"
START_MARKER = "<!-- MERGED_PRS_START -->"
END_MARKER = "<!-- MERGED_PRS_END -->"


def fetch_merged_prs() -> list[dict]:
    cmd = [
        "gh",
        "search",
        "prs",
        "--author",
        USERNAME,
        "--merged",
        "--sort",
        "updated",
        "--order",
        "desc",
        "--limit",
        str(LIMIT),
        "--json",
        "repository,title,number,url,closedAt",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    prs = json.loads(result.stdout)
    prs = [pr for pr in prs if pr["repository"]["nameWithOwner"] not in EXCLUDE_REPOS]
    prs.sort(key=lambda pr: pr.get("closedAt") or "", reverse=True)
    return prs


def escape_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def render_table(prs: list[dict]) -> str:
    lines = [
        f"{START_MARKER}",
        "| Repo | PR | Merged |",
        "| :--- | :--- | :---: |",
    ]
    for pr in prs:
        repo = pr["repository"]["nameWithOwner"]
        number = pr["number"]
        title = escape_cell(pr["title"])
        url = pr["url"]
        date = (pr.get("closedAt") or "")[:10]
        lines.append(f"| `{repo}` | [#{number} {title}]({url}) | `{date}` |")
    lines.append("")
    lines.append(
        f'<p align="center"><sub><a href="https://github.com/search?q=author%3A{USERNAME}+is%3Apr+is%3Amerged&type=pullrequests">View all merged PRs on GitHub →</a></sub></p>'
    )
    lines.append(END_MARKER)
    return "\n".join(lines)


def main() -> None:
    prs = fetch_merged_prs()
    content = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        flags=re.DOTALL,
    )
    if not pattern.search(content):
        raise SystemExit(f"Markers {START_MARKER} / {END_MARKER} not found in {README_PATH}")
    updated = pattern.sub(render_table(prs), content, count=1)
    if updated != content:
        README_PATH.write_text(updated, encoding="utf-8")
        print(f"Updated {README_PATH} with {len(prs)} merged PRs.")
    else:
        print("README.md is already up to date.")


if __name__ == "__main__":
    main()
