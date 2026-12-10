"""Apply the Day 24 guideline heading convention to a snapshot.

PointPillars emits the vehicle length axis from +X (yaw 0).  Day 24
guideline_v0 defines the canonical forward axis as -Y, so rotate every
heading by -90 degrees while preserving all box geometry and frame IDs.
"""

import argparse
import csv
import math
from pathlib import Path

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("src", type=Path)
    parser.add_argument("dst", type=Path)
    args = parser.parse_args()
    with args.src.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    if not rows or not set(FIELDS) <= set(rows[0]):
        raise SystemExit("snapshot thiếu cột chuẩn")
    for row in rows:
        row["yaw"] = f"{(float(row['yaw']) - math.pi / 2) % math.tau:.6f}"
    with args.dst.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} cuboid: +X -> -Y ({args.dst})")


if __name__ == "__main__":
    main()
