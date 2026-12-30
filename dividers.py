#!/usr/bin/env python3
"""Laser-cut SVGs for toy car dividers (half-lap egg-crate grid). Units: mm."""
import argparse

BED_W = 300
MARGIN, GAP = 2, 1.5


def strip(length, height, notch_starts, slot, depth):
    """Outline of a strip as finished (no kerf), notched on its top edge, clockwise."""
    pts = []
    for x in notch_starts:
        a, b = max(x, 0), min(x + slot, length)
        if a == 0:  # end notch (corner / T joint)
            pts += [(0, depth), (b, depth), (b, 0)]
        elif b == length:
            pts += [(a, 0), (a, depth), (length, depth)]
        else:
            pts += [(a, 0), (a, depth), (b, depth), (b, 0)]
    if pts[0] != (0, depth):
        pts.insert(0, (0, 0))
    if pts[-1] != (length, depth):
        pts.append((length, 0))
    return pts + [(length, height), (0, height)]


def offset(pts, d):
    """Grow a clockwise (on screen) rectilinear polygon outward by d."""
    out = []
    for i, (x, y) in enumerate(pts):
        nx = ny = 0
        for (x0, y0), (x1, y1) in ((pts[i - 1], (x, y)), ((x, y), pts[(i + 1) % len(pts)])):
            if y0 == y1:  # horizontal edge
                ny = -d if x1 > x0 else d
            else:
                nx = d if y1 > y0 else -d
        out.append((x + nx, y + ny))
    return out


def path(pts, dx=0, dy=0):
    d = " L ".join(f"{x + dx:.3f},{y + dy:.3f}" for x, y in pts)
    return f'<path d="M {d} Z"/>'


def write(name, paths, w, h):
    with open(name, "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" '
                f'viewBox="0 0 {w} {h}">\n<g fill="none" stroke="#ff0000" stroke-width="0.1">\n'
                + "\n".join(paths) + "\n</g>\n</svg>\n")
    print("wrote", name)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--kerf", type=float, default=0.2, help="width of material burnt away")
    p.add_argument("--thickness", type=float, default=6.0, help="measured MDF thickness")
    p.add_argument("--clearance", type=float, default=0.0, help="slot width minus thickness")
    p.add_argument("--height", type=float, default=18.0, help="wall height")
    p.add_argument("--width", type=float, default=197.5, help="module outer width")
    p.add_argument("--length", type=float, default=280, help="module outer length")
    p.add_argument("--cols", type=int, default=4)
    p.add_argument("--rows", type=int, default=3)
    p.add_argument("--board", type=float, default=200, help="board width (the other side is 300)")
    a = p.parse_args()

    t, k = a.thickness, a.kerf
    slot = t + a.clearance
    depth = a.height / 2 + 0.1  # 0.1 relief so joints seat flush

    def starts(total, cells):
        pitch = (total - t) / cells
        s = [i * pitch - a.clearance / 2 for i in range(cells + 1)]
        s[0], s[-1] = 0, total - slot  # keep end notches open
        return s

    def part(length, notches, s=slot):
        return offset(strip(length, a.height, notches, s, depth), k / 2)

    # Long walls first, then short ones. Long walls are flipped at assembly.
    parts = [part(a.length, starts(a.length, a.rows))] * (a.cols + 1)
    parts += [part(a.width, starts(a.width, a.cols))] * (a.rows + 1)

    sheets, y = [[]], MARGIN
    for pts in parts:
        h = a.height + k
        if y + h > a.board - MARGIN:
            sheets.append([])
            y = MARGIN
        sheets[-1].append(path(pts, MARGIN + k / 2, y + k / 2))
        y += h + GAP
    for i, s in enumerate(sheets, 1):
        suffix = f"_{i}" if len(sheets) > 1 else ""
        size = "" if a.board == 200 else f"_board{a.board:g}"
        write(f"module{suffix}_kerf{k:g}{size}.svg", s, BED_W, f"{a.board:g}")

    # Kerf test: 10 adjacent 10x20 pieces (11 parallel cuts).
    test = [f'<path d="M {10 + 10 * i},10 v 20"/>' for i in range(11)]
    test += ['<path d="M 10,10 h 100"/>', '<path d="M 10,30 h 100"/>']
    write("test_kerf.svg", test, 120, 40)

    # Fit test: two short strips with one notch each; they slot into each other.
    fit = strip(40, a.height, [17], slot, depth)
    write("test_fit.svg",
          [path(offset(fit, k / 2), 5, 5), path(offset(fit, k / 2), 50, 5)],
          95, a.height + 10)

    print(f"cells: {(a.width - t) / a.cols - t:.1f} x {(a.length - t) / a.rows - t:.1f} mm")


if __name__ == "__main__":
    main()
