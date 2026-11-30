#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
from pathlib import Path


def main() -> int:
    subjects = [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(Path("evidence").glob("*-subject.json"))
    ]
    if len(subjects) != 3:
        raise SystemExit(f"Expected three image subjects, found {len(subjects)}.")

    Path("evidence/container-inventory.json").write_text(
        json.dumps(subjects, indent=2), encoding="utf-8"
    )
    with Path("evidence/container-inventory.csv").open(
        "w", newline="", encoding="utf-8"
    ) as output:
        writer = csv.DictWriter(
            output,
            fieldnames=["image_key", "subject_name", "subject_digest", "platform"],
        )
        writer.writeheader()
        writer.writerows(
            {
                "image_key": row["image_key"],
                "subject_name": row["subject_name"],
                "subject_digest": row["subject_digest"],
                "platform": row["platform"],
            }
            for row in subjects
        )

    print(json.dumps(subjects, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
