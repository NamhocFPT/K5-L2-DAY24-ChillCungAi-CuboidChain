"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Day 24 Sprint Script (Nhóm ChillCungAi · Script lead: TV3 / Thang).
Keeps the 3 starter rules (R_DAY, R_SIZE, R_PTS) and adds 6 geometric/point-cloud rules:
  - R_DAY_WIDE     (E2): wider-ring ground check when starter 4 m ring has too few ground points
  - R_CLUTTER      (E6): high mid-height surrounding clutter density (bushes/hedges/foliage ghosts)
  - R_OVERLAP      (E6): duplicate or heavily overlapping cuboids (BEV-IoU > 0.30)
  - R_ROOF_CLIP    (E3): large fraction of column points clipped above box top (height too small / box sunk)
  - R_HEADING_PCA  (E1): PCA principal-axis misalignment (>45°) or same-lane 180° heading flip
  - R_LW_SWAP      (E1): directional vehicle/cyclist has l < w (90° heading/dimension swap, ĐX-06)
  - R_OCCLUDED_RAY (E8): close foreground cuboid blocks ≥90% of angular span while occluded=0
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
VEHICLES = {"Car", "Truck", "Bus"}
VRU = {"Cyclist", "Pedestrian"}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def ground_z_wide(self, box, margin=8.0, min_pts=8):
        """Fallback ground estimator on an 8 m ring for distant (>25 m) sparse regions."""
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + margin) & (v <= w + margin) & ((u > l) | (v > w)), 2]
        if len(z) < min_pts:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.12) & (z <= ground + 0.18)) < min_pts:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


# ---------- Geometry helpers ----------

def _corners_bev(b):
    c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
    return [
        (b["x"] + c * u - s * v, b["y"] + s * u + c * v)
        for u, v in (
            (b["l"] / 2, b["w"] / 2),
            (-b["l"] / 2, b["w"] / 2),
            (-b["l"] / 2, -b["w"] / 2),
            (b["l"] / 2, -b["w"] / 2),
        )
    ]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _clip_poly(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        def inside(p):
            return (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0

        def intersect(p, q):
            dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], bx - ax, by - ay
            denom = dx * ey - dy * ex
            if abs(denom) < 1e-12:
                return p
            t = ((ax - p[0]) * ey - (ay - p[1]) * ex) / denom
            return p[0] + t * dx, p[1] + t * dy

        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(intersect(p, q))
                out.append(q)
            elif inside(p):
                out.append(intersect(p, q))
        if not out:
            return []
    return out


def bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2 + 1.0:
        return 0.0
    inter = _clip_poly(_corners_bev(a), _corners_bev(b))
    inter_area = _poly_area(inter) if len(inter) >= 3 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter_area
    return inter_area / union if union > 0 else 0.0


def _angle_diff(a, b):
    d = abs(a - b) % math.tau
    return min(d, math.tau - d)


def _angular_span(box):
    angs = [math.atan2(y, x) for x, y in _corners_bev(box)]
    a0 = angs[0]
    unw = [a0 + ((a - a0 + math.pi) % math.tau - math.pi) for a in angs]
    return min(unw), max(unw)


# ---------- Starter 3 rules ----------

def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                         for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---------- New rules added by ChillCungAi (TV3 / Script lead) ----------

def rule_day_wide(box, ctx):
    """Catch E2 on distant/sparse boxes where starter 4 m ground_z returns None."""
    if ctx.ground_z(box) is not None:
        return []
    ground = ctx.ground_z_wide(box, margin=8.0, min_pts=8)
    if ground is None:
        return []
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if abs(bottom - ground) > 0.35 else []


def rule_clutter(box, ctx):
    """Catch E6 ghost boxes embedded inside continuous foliage/hedges/walls.

    Real Cyclist/Pedestrian objects are spatially isolated at mid-body height,
    whereas false-positive detections on bush strips have dense continuous points
    in the immediate surrounding ring (outside other labeled boxes).
    """
    pts_in = ctx.points_in_box(box)
    n_in = len(pts_in)
    if n_in < 5:
        return []  # already handled by rule_pts
    u, v = ctx.footprint(box)
    l2, w2 = box["l"] / 2, box["w"] / 2
    bottom, top = box["z"] - box["h"] / 2, box["z"] + box["h"] / 2
    ring_mask = (
        (u <= l2 + 1.2) & (v <= w2 + 1.2)
        & ((u > l2 + 0.15) | (v > w2 + 0.15))
        & (ctx.points[:, 2] >= bottom + 0.35)
        & (ctx.points[:, 2] <= top + 0.5)
    )
    ring_pts = ctx.points[ring_mask]
    if len(ring_pts) == 0:
        return []
    # Exclude points belonging to neighboring cuboids so crowded traffic is not penalized
    for other in ctx.neighbors(box, max(box["l"], 4.0) + 3.0):
        dx = ring_pts[:, 0] - other["x"]
        dy = ring_pts[:, 1] - other["y"]
        c, s = math.cos(other["yaw"]), math.sin(other["yaw"])
        ou = np.abs(c * dx + s * dy)
        ov = np.abs(-s * dx + c * dy)
        in_other = (ou <= other["l"] / 2 + 0.1) & (ov <= other["w"] / 2 + 0.1)
        ring_pts = ring_pts[~in_other]
        if len(ring_pts) == 0:
            return []
    ratio = len(ring_pts) / max(n_in, 1)
    if box["cls"] in VRU and len(ring_pts) >= 20 and ratio >= 0.80:
        return ["E6"]
    if box["cls"] in VEHICLES and n_in <= 15 and len(ring_pts) >= 8 and ratio >= 1.0:
        return ["E6"]
    return []


def rule_overlap(box, ctx):
    """Catch E6 duplicate/overlapping cuboids with BEV-IoU > 0.30."""
    for other in ctx.neighbors(box, (box["l"] + 15.0)):
        if bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_roof_clip(box, ctx):
    """Catch E3 (box height too short / vertically clipped) when a large share of
    the vertical point column sits directly above the cuboid top face.
    """
    if box["cls"] not in VEHICLES:
        return []
    pts_in = ctx.points_in_box(box)
    u, v = ctx.footprint(box)
    top = box["z"] + box["h"] / 2
    above = ctx.points[
        (u <= box["l"] / 2) & (v <= box["w"] / 2)
        & (ctx.points[:, 2] > top + 0.02) & (ctx.points[:, 2] <= top + 0.65)
    ]
    total = len(pts_in) + len(above)
    if total > 0 and ((len(above) >= 8 and (len(above) / total) >= 0.45)
                      or (len(above) >= 35 and (len(above) / total) >= 0.20)):
        return ["E3"]
    return []


def rule_heading_pca(box, ctx):
    """Catch E1 heading errors on vehicles:
    (a) 90°/oblique rotation: non-ground points around the vehicle center form a
        clearly elongated wall/body whose PCA principal axis deviates >40° from yaw.
    (b) 180° flip in same lane: >=2 close vehicles in the exact same lane corridor
        agree on heading within 25°, while this box points opposite (>=150°).
    """
    if box["cls"] not in VEHICLES:
        return []
    ground = ctx.ground_z(box)
    g_ref = ground if ground is not None else (box["z"] - box["h"] / 2)
    # (a) Isotropic local patch around box center catches 90°-rotated boxes whose
    # narrow width would otherwise clip the real vehicle side wall.
    rad = 2.5
    dx = ctx.points[:, 0] - box["x"]
    dy = ctx.points[:, 1] - box["y"]
    patch = ctx.points[
        (dx * dx + dy * dy <= rad * rad)
        & (ctx.points[:, 2] >= g_ref + 0.35)
        & (ctx.points[:, 2] <= box["z"] + box["h"] / 2 + 0.4)
    ]
    if len(patch) >= 300:
        xy = patch[:, :2] - np.mean(patch[:, :2], axis=0)
        cov = np.cov(xy.T)
        eigvals, eigvecs = np.linalg.eigh(cov)
        lam_small, lam_large = float(eigvals[0]), float(eigvals[1])
        if lam_small > 1e-6 and (lam_large / lam_small) >= 4.0:
            major = eigvecs[:, 1]
            proj = xy @ major
            span = float(np.percentile(proj, 98) - np.percentile(proj, 2))
            if span >= 2.5:
                pca_yaw = math.atan2(float(major[1]), float(major[0]))
                diff = _angle_diff(box["yaw"], pca_yaw)
                axis_err = min(diff, math.pi - diff)
                if math.degrees(axis_err) > 45.0:
                    return ["E1"]

    # (b) Same-lane corridor 180° flip check against >=2 aligned neighbors
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    corridor = []
    for other in ctx.neighbors(box, 20.0):
        if other["cls"] not in VEHICLES:
            continue
        odx = other["x"] - box["x"]
        ody = other["y"] - box["y"]
        long_d = abs(c * odx + s * ody)
        lat_d = abs(-s * odx + c * ody)
        if lat_d <= 1.6 and 3.5 <= long_d <= 20.0:
            corridor.append(other)
    if len(corridor) >= 2:
        opp = [o for o in corridor if math.degrees(_angle_diff(box["yaw"], o["yaw"])) >= 150.0]
        same = [o for o in corridor if math.degrees(_angle_diff(box["yaw"], o["yaw"])) <= 25.0]
        if len(opp) >= 2 and len(same) == 0:
            return ["E1"]
    return []


def rule_occluded_ray(box, ctx):
    """Catch E8 when a very close foreground cuboid (<=4.5 m from ego) blocks >=90%
    of a nearby cuboid's (<=20 m) angular span from the ego sensor, yet occluded=0.
    """
    if box["occluded"]:
        return []
    b_dist = math.hypot(box["x"], box["y"])
    if not (6.0 < b_dist <= 20.0):
        return []
    ba0, ba1 = _angular_span(box)
    b_width = max(ba1 - ba0, 1e-6)
    for other in ctx.boxes:
        if other["id"] == box["id"]:
            continue
        o_dist = math.hypot(other["x"], other["y"])
        if o_dist > 4.5 or o_dist >= b_dist - 3.0:
            continue
        oa0, oa1 = _angular_span(other)
        shift = round((ba0 - oa0) / math.tau) * math.tau
        oa0 += shift
        oa1 += shift
        inter = max(0.0, min(ba1, oa1) - max(ba0, oa0))
        if inter / b_width >= 0.90:
            return ["E8"]
    return []


def rule_lw_swap(box, ctx):
    """Catch E1 90-degree heading/dimension swap when l < w on vehicles/cyclists (ĐX-06)."""
    if box["cls"] in ("Car", "Truck", "Bus", "Cyclist") and box["l"] < box["w"]:
        return ["E1"]
    return []


# ---------- Snapshot / point-cloud I/O and CLI ----------

def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
