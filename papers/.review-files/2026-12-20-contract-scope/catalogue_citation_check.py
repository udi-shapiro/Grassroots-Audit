#!/usr/bin/env python3
"""Check common inherited citations in GLP's abstract contract catalogue."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

RELATION = re.compile(r"\b(?:unites|inherits from|extends|is a subcontract of|renames)\b", re.I)


def pattern(name: str) -> re.Pattern[str]:
    return re.compile(r"(^|[^A-Za-z])" + re.escape(name) + r"([^A-Za-z]|$)", re.I)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True, help="Checkout root for EShapiro2/GLP")
    args = parser.parse_args()
    paths = sorted((args.root / "calculus" / "abstract").glob("*/logic-pragmas.txt"))
    texts = {path.read_text(encoding="utf-8").splitlines()[0]: path.read_text(encoding="utf-8")
             for path in paths}
    names = sorted(texts, key=len, reverse=True)

    parents: dict[str, set[str]] = {}
    for name, text in texts.items():
        relation = next((line for line in text.splitlines()[1:5] if RELATION.search(line)), "")
        mentioned = {other for other in names if other != name and pattern(other).search(relation)}
        parents[name] = {other for other in mentioned
                         if not any(other != longer and other in longer and pattern(longer).search(relation)
                                    for longer in mentioned)}

    def ancestors(name: str) -> set[str]:
        found: set[str] = set()
        queue = list(parents[name])
        while queue:
            item = queue.pop()
            if item not in found:
                found.add(item)
                queue.extend(parents[item])
        return found

    citations: dict[str, set[str]] = {}
    for name, text in texts.items():
        citations[name] = {
            f"{source}:{match.group(1)}"
            for source in names
            for match in re.finditer(r"\b" + re.escape(source) + r":(\d+)\b", text)
        }

    overlaps = []
    for contract, direct in parents.items():
        direct = sorted(direct)
        for index, left in enumerate(direct):
            for right in direct[index + 1:]:
                common = ancestors(left) & ancestors(right)
                for source in sorted(common):
                    acts = sorted(citations[left] & citations[right] &
                                  {item for item in citations[left] if item.startswith(source + ":")})
                    if acts:
                        overlaps.append((contract, left, right, source, acts))

    print(f"{len(texts)} abstract contracts checked")
    for contract, left, right, source, acts in overlaps:
        print(f"{contract}: {left} and {right} both cite {', '.join(acts)} from {source}")
    expected = [("Warded Groups", "Groups", "Guardians", "Friendship", ["Friendship:2"])]
    if overlaps != expected:
        raise SystemExit(f"unexpected overlap set: {overlaps!r}")


if __name__ == "__main__":
    main()
