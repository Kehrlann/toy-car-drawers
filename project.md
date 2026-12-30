# Project context

Last updated: 2026-12-30. 14 modules are needed.

## Goal

Laser-cut SVG files for the dividers of a toy car storage tray. The back board is
**out of scope**. Usage instructions are in [readme.md](readme.md).

It follows an earlier tray made of notched wooden strips glued on a back panel
(8 columns × 3 rows). Photos: `~/Downloads/Photos-1-001/` (HEIC).

## Machine and material

- OMTech K40+, 20 × 30 cm cutting area
- 6 mm MDF, cut in multiple passes (a trial cut worked)
- Full boards are 20 × 30 cm; there are also some 10.5 × 30 cm boards
- Kerf unknown: estimated by eye at about 1 mm

## Requirements and decisions

| Item | Value | Source |
|---|---|---|
| Total size | 40 cm nominal, probably 39.5 cm, by 28 cm | requirement (was 42 × 28) |
| Modules | two, side by side, glued on the back board | requirement: fits the bed |
| Module size | 197.5 × 280 mm | follows from 39.5 cm total |
| Wall height | 18 mm | requirement |
| Grid per module | 4 × 3 cells, about 41.9 × 85.3 mm | design choice, matches the old tray's 8 × 3 |
| Joints | half-lap notches, also at corners and T joints | design choice, as on the old tray |
| Middle wall | 12 mm (two module walls) | consequence of two modules |

## How it is built

`dividers.py` (Python 3, no dependencies) writes all the SVGs. Change its options
or code and rerun it rather than editing the SVGs by hand.

- Units are mm. Cut lines are pure red (`#ff0000`), 0.1 mm, no fill.
- Kerf is compensated in the geometry (outlines grown by half the kerf), so the
  laser software must apply no offset of its own.
- Notches are cut in one edge of each strip, 0.1 mm deeper than half the height.
  At assembly the long strips are flipped over onto the short ones.
- Stacked strips share one cut line (no gap). Full-length lines are written
  last in the SVG; the laser software may reorder them.
- One module is about 3.4 m of cutting on a full board (5.1 m without sharing).
- Each module has 5 long strips (280 mm) and 4 short strips (197.5 mm).

| Board | Files | Boards needed for both modules |
|---|---|---|
| 20 × 30 cm | `module_kerf0.2.svg`, cut twice | 2 |
| 10.5 × 30 cm (`--board 105`) | `module_1_…` and `module_2_…_board105.svg`, each cut twice | 4 |

## Current state

- SVGs generated with 197.5 mm width, 18 mm height, **0.2 mm kerf, 6.0 mm MDF**.
  The last two are assumptions, not measurements.
- One 6 mm MDF module took about 1 h (3 passes at about 4 mm/s), before cut lines
  were shared. 3 mm poplar plywood was suggested as a faster material; not yet
  decided or tested (use `--thickness` with the measured value).
- Shared-line layout checked: every strip edge is still cut.

## Open items

1. Cut `test_kerf.svg` and measure the kerf (gap ÷ 11). The 1 mm eye estimate is
   much larger than the 0.2 mm assumed, so this matters.
2. Measure the real MDF thickness.
3. Regenerate, then check the joint with `test_fit.svg`.
4. Confirm the final total width (39.5 cm is "probably").
5. Check that the widest car fits a 41.9 mm cell.
