#!/usr/bin/env python3
"""Rafraîchit les chiffres du profil depuis le dépôt everything-for-hacking.

Les valeurs affichées dans README.md sont générées à partir de l'index public
des writeups et de l'API GitHub : aucune saisie manuelle.

    python3 scripts/refresh_stats.py          # réécrit README.md
    python3 scripts/refresh_stats.py --check  # code retour 1 si README.md est périmé
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SOURCE_REPO = "kadohack12/everything-for-hacking"
SOURCE_BRANCH = "main"
PROFILE_USER = "kadohack12"
README = Path(__file__).resolve().parent.parent / "README.md"

RAW = f"https://raw.githubusercontent.com/{SOURCE_REPO}/{SOURCE_BRANCH}"
API = "https://api.github.com"

CONSOLE_START, CONSOLE_END = "<!-- CONSOLE:START -->", "<!-- CONSOLE:END -->"
STATS_START, STATS_END = "<!-- STATS:START -->", "<!-- STATS:END -->"

# Ordre d'affichage dans la ligne « plateformes » du terminal.
PLATFORMS = ("cylab", "autres", "hackropole", "tryhackme")
LABELS = {
    "cylab": "CyLab/picoCTF",
    "autres": "autres CTF",
    "hackropole": "Hackropole",
    "tryhackme": "TryHackMe",
}


def get(url: str) -> str:
    headers = {"User-Agent": "kadohack12-profile-stats"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith(API):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def platform_of(heading: str) -> str:
    lowered = heading.lower()
    if "cylab" in lowered or "picoctf" in lowered:
        return "cylab"
    if "tryhackme" in lowered:
        return "tryhackme"
    if "hackropole" in lowered or "fcsc" in lowered:
        return "hackropole"
    return "autres"


def parse_index(markdown: str) -> tuple[dict[str, int], int]:
    counts = dict.fromkeys(PLATFORMS, 0)
    authors: set[str] = set()
    section = "autres"
    for line in markdown.splitlines():
        if line.startswith("### "):
            section = platform_of(line)
            continue
        if "[Writeup](" not in line:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        counts[section] += 1
        author = cells[-3] if len(cells) > 3 else ""
        match = re.search(r"\[([^\]]+)\]", author)
        for name in (match.group(1) if match else author).split(","):
            name = name.strip()
            if name and name not in {"—", "Prénom Nom ou pseudo"}:
                authors.add(name.lower())
    return counts, len(authors)


def count_courses() -> tuple[int, int]:
    modules = len(
        re.findall(r"^\|\s*\d{2}\s*\|", get(f"{RAW}/cours/README.md"), flags=re.MULTILINE)
    )
    tree = json.loads(get(f"{API}/repos/{SOURCE_REPO}/git/trees/{SOURCE_BRANCH}?recursive=1"))
    fiches = sum(
        1
        for item in tree.get("tree", [])
        if re.fullmatch(r"cours/[^/]+/\d+-[^/]+\.md", item["path"])
    )
    return modules, fiches


def count_public_repos() -> int:
    return int(json.loads(get(f"{API}/users/{PROFILE_USER}"))["public_repos"])


def console_block(counts: dict[str, int], authors: int, modules: int, fiches: int, repos: int) -> str:
    def row(label: str, value: str) -> str:
        return f"{label} {'.' * (23 - len(label))} {value}"

    platforms = " · ".join(f"{LABELS[name]} {counts[name]}" for name in PLATFORMS)
    body = [
        "kadohack12@porto-novo:~$ whoami",
        "kadohack12 — cybersécurité · IA locale · automatisation",
        "",
        "kadohack12@porto-novo:~$ cat /etc/principles",
        "[+] Souveraineté      -> les outils tournent en local, zéro télémétrie",
        "[+] Human-in-the-loop -> aucune action sensible sans validation explicite",
        "[!] Sécurité          -> une illusion. Vérifie tout. Ne crois rien.",
        "",
        "kadohack12@porto-novo:~$ ls ~/focus",
        "purple-team/  reverse/  forensics/  local-llm/  automatisation/",
        "",
        "kadohack12@porto-novo:~$ ./stats --summary",
        row("writeups publiés", str(sum(counts.values()))),
        row("contributeurs", str(authors)),
        row("cours", f"{modules} modules · {fiches} fiches"),
        row("plateformes", platforms),
        row("dépôts publics", str(repos)),
        "",
        "kadohack12@porto-novo:~$ _",
    ]
    return f"{CONSOLE_START}\n```console\n" + "\n".join(body) + "\n```\n" + CONSOLE_END


def stats_block(total: int, authors: int, modules: int, fiches: int, repos: int) -> str:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    table = [
        "| Writeups publiés | Contributeurs | Cours | Dépôts publics |",
        "| :---: | :---: | :---: | :---: |",
        f"| **{total}** | **{authors}** | **{modules} modules**<br/>**{fiches} fiches** | **{repos}** |",
        "",
        "<sub>Dernière vérification : "
        f"{today} · régénéré chaque lundi par "
        "[`scripts/refresh_stats.py`](scripts/refresh_stats.py).</sub>",
    ]
    return f"{STATS_START}\n" + "\n".join(table) + f"\n{STATS_END}"


def replace_block(text: str, start: str, end: str, new: str) -> str:
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(text):
        raise SystemExit(f"Bloc {start} introuvable dans README.md")
    return pattern.sub(lambda _: new, text, count=1)


def main() -> int:
    counts, authors = parse_index(get(f"{RAW}/writeups/README.md"))
    modules, fiches = count_courses()
    repos = count_public_repos()
    total = sum(counts.values())

    current = README.read_text(encoding="utf-8")
    updated = replace_block(current, CONSOLE_START, CONSOLE_END,
                            console_block(counts, authors, modules, fiches, repos))
    updated = replace_block(updated, STATS_START, STATS_END,
                            stats_block(total, authors, modules, fiches, repos))

    if "--check" in sys.argv:
        if updated != current:
            print("README.md est périmé : lancez python3 scripts/refresh_stats.py", file=sys.stderr)
            return 1
        print("README.md est à jour.")
        return 0

    if updated == current:
        print("Aucun changement.")
        return 0

    README.write_text(updated, encoding="utf-8")
    print(f"README.md mis à jour : {total} writeups, {authors} contributeurs, "
          f"{modules} modules, {fiches} fiches, {repos} dépôts.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
