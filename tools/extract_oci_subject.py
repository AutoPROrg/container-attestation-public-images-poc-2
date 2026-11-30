#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import tarfile
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract a Linux amd64 image manifest from OCI archive.")
    parser.add_argument("--archive", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--image-key", required=True)
    parser.add_argument("--subject-name", required=True)
    parser.add_argument("--github-output")
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    with tarfile.open(args.archive) as archive:
        index = json.load(archive.extractfile(archive.getmember("index.json")))
        descriptors = [
            item
            for item in index.get("manifests") or []
            if (item.get("platform") or {}).get("os") == "linux"
            and (item.get("platform") or {}).get("architecture") == "amd64"
        ]
        if len(descriptors) != 1:
            raise SystemExit(f"Expected one linux/amd64 manifest, found {len(descriptors)}.")

        digest = descriptors[0]["digest"]
        hex_digest = digest.removeprefix("sha256:")
        source = archive.extractfile(archive.getmember(f"blobs/sha256/{hex_digest}"))
        if source is None:
            raise SystemExit("Could not read the OCI manifest blob.")

        manifest_path = output_dir / f"{args.image_key}-manifest.json"
        with manifest_path.open("wb") as target:
            shutil.copyfileobj(source, target)

    actual = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
    if actual != hex_digest:
        raise SystemExit(f"Manifest digest mismatch: expected {hex_digest}, got {actual}.")

    row = {
        "image_key": args.image_key,
        "subject_name": args.subject_name,
        "subject_digest": digest,
        "manifest_path": str(manifest_path.resolve()),
        "platform": "linux/amd64",
    }
    (output_dir / f"{args.image_key}-subject.json").write_text(
        json.dumps(row, indent=2), encoding="utf-8"
    )

    if args.github_output:
        with open(args.github_output, "a", encoding="utf-8") as output:
            output.write(f"subject_name={args.subject_name}\n")
            output.write(f"subject_digest={digest}\n")
            output.write(f"manifest_path={manifest_path.resolve()}\n")

    print(json.dumps(row, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
