#!/usr/bin/env python3
"""sqllint: Zero-dependency CLI to format SQL queries and list CREATE TABLE names."""
import argparse, re, sys

KW = ["SELECT", "FROM", "WHERE", "INNER JOIN", "LEFT JOIN", "JOIN", "ON", "GROUP BY", "ORDER BY", "LIMIT"]

def format_sql(sql: str) -> str:
    out = re.sub(r"\s+", " ", sql).strip()
    for k in KW:
        out = re.sub(r"\s*\b" + k.replace(" ", r"\s+") + r"\b", "\n" + k, out, flags=re.IGNORECASE)
    return out.lstrip("\n")

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Format SQL offline without uploading schemas.")
    p.add_argument("file", nargs="?", help="SQL file (reads stdin if omitted)")
    args = p.parse_args(argv)
    txt = open(args.file, "r", encoding="utf-8", errors="replace").read() if args.file else sys.stdin.read()
    print(format_sql(txt))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
