#!/usr/bin/env python3
import argparse
import html
import json
import re
from pathlib import Path


OWNER = "Armanasq"


def replace_section(source, start, end, body):
    if source.count(start) != 1 or source.count(end) != 1 or source.index(start) >= source.index(end):
        raise ValueError("Missing, duplicated or reversed section markers")
    before, rest = source.split(start, 1)
    _, after = rest.split(end, 1)
    return before + start + "\n" + body + "\n" + end + after


def safe(value):
    return html.escape(str(value if value is not None else ""), quote=True)


def repository_url(name, url):
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+", name) or name in {".", ".."}:
        raise ValueError("Invalid repository name")
    expected = f"https://github.com/{OWNER}/{name}"
    if not isinstance(url, str) or url.casefold() != expected.casefold():
        raise ValueError("Unexpected repository URL")
    return expected


def render(readme, snapshot):
    featured = snapshot.get("featured", [])[:8]
    seen = set()
    rows = ['<table><tr><th>Project</th><th>Research area</th><th>Implementation or evidence</th></tr>']
    for item in featured:
        name = item["name"]
        url = repository_url(name, item["url"])
        if name.casefold() in seen:
            raise ValueError("Duplicate featured repository")
        seen.add(name.casefold())
        label = item.get("label") or name
        rows.append(f'<tr><td><a href="{safe(url)}">{safe(label)}</a></td><td>{safe(item.get("area", "Research"))}</td><td>{safe(item.get("description", ""))}</td></tr>')
    rows.append("</table>")
    projects = "\n".join(rows) if featured else "No featured public repositories were returned by the snapshot."
    readme = replace_section(readme, "<!-- featured:start -->", "<!-- featured:end -->", projects)
    events = ['<table><tr><th>Date (UTC)</th><th>Public activity</th><th>Repository</th></tr>']
    for item in snapshot.get("events", [])[:5]:
        full_name = item.get("repository", "")
        owner, sep, name = full_name.partition("/")
        if not sep or owner.casefold() != OWNER.casefold():
            continue
        try:
            url = repository_url(name, item.get("url"))
        except ValueError:
            continue
        events.append(f'<tr><td>{safe((item.get("date") or "")[:10])}</td><td>{safe(item.get("action", ""))}</td><td><a href="{safe(url)}">{safe(name)}</a></td></tr>')
    events.append("</table>")
    activity = "\n".join(events) if len(events) > 2 else "No recent owned public repository events are available in this snapshot."
    return replace_section(readme, "<!-- activity:start -->", "<!-- activity:end -->", activity)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--readme", type=Path, default=Path("README.md"))
    parser.add_argument("--snapshot", type=Path, default=Path("data/public-snapshot.json"))
    args = parser.parse_args()
    original = args.readme.read_text(encoding="utf-8")
    result = render(original, json.loads(args.snapshot.read_text(encoding="utf-8")))
    if result != original:
        args.readme.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()
