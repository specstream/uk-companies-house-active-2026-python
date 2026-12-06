#!/usr/bin/env python3
"""Zero dependency Python CLI to explore SpecStream's UK Companies House Active Corporations 2026 CC BY 4.0 sample."""

import collections, csv, io, sys, urllib.request

CSV_URL = "https://huggingface.co/datasets/SpecStreamAI/uk-companies-house-active-2026/resolve/main/uk-companies-house-active-2026.csv"


def main() -> int:
    req = urllib.request.Request(CSV_URL, headers={"User-Agent": "specstream-explore/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        text = resp.read().decode("utf-8", "replace")
    rows = list(csv.DictReader(io.StringIO(text)))
    print(f"Dataset: UK Companies House Active Corporations 2026")
    print(f"Sample rows loaded: {len(rows):,} (from 5,033,705 live records at https://specstream.ai/data/uk-company)")
    if rows:
        print("Columns:", ", ".join(rows[0].keys()))
        counts = collections.Counter((r.get("region") or "Unknown").strip() for r in rows)
        print("\nTop values for region:")
        for val, cnt in counts.most_common(10):
            print(f"  {val}: {cnt:,}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
