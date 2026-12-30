# Instructions

[← Back to the readme](readme.md)

Egg-crate dividers in 6 mm MDF, cut on an OMTech K40+ (20 × 30 cm bed).
Two modules of 19.75 × 28 cm, glued side by side on the back board (39.5 × 28 cm total).

- Cells: 8 × 3, each about 42 × 85 mm
- Wall height: 18 mm
- Middle wall: 12 mm (the two module walls side by side)

## Files

| File | Purpose |
|---|---|
| `test_kerf.svg` | measures the kerf |
| `test_fit.svg` | two small pieces to check the joint |
| `module_kerf0.2.svg` | one module, **cut it twice** |
| `dividers.py` | regenerates the SVGs |

The files currently assume a **0.2 mm kerf** and **6.0 mm MDF**. These are guesses:
do steps 1 to 4 before cutting the modules.

## 1. Measure the kerf

The kerf is the width of material the laser burns away.

1. Cut `test_kerf.svg` with the same power, speed, focus and number of passes as
   for the real parts.
2. Push the 10 small pieces tightly to one end of their hole.
3. Measure the remaining gap.
4. **Kerf = gap ÷ 11**. For example, a 2.2 mm gap means a 0.2 mm kerf.

## 2. Measure the MDF

Use calipers, in a few places. "6 mm" MDF is often 5.8 to 6.2 mm.

## 3. Regenerate the files

With your own values (this example uses 0.25 and 5.9):

```sh
python3 dividers.py --kerf 0.25 --thickness 5.9
```

This rewrites `test_fit.svg` and creates `module_kerf0.25.svg`.
Use the file named after your kerf, not an older one.

## 4. Check the fit

Cut `test_fit.svg` and slot the two pieces together. They should go in by hand,
with light pressure, and sit flush.

| Result | Add to the command |
|---|---|
| Too tight | `--clearance 0.1` |
| Too loose | `--clearance -0.1` |

Regenerate and test again until it is right.

## 5. Cut the modules

Cut the module file **twice**, one sheet per module.

- Red lines are cuts.
- Neighbouring strips **share one cut line**. Run all passes without moving the
  board, and do not remove parts until the last pass is done.
- Set any kerf offset in the laser software to **zero**: the files already include it.
- Check that the size on import is 300 × 200 mm (no rescaling).
- The parts cover about 28 × 16.5 cm. Place the panel square and check that the
  head can reach the whole area before firing.

Each sheet gives 5 long strips (28 cm) and 4 short strips (19.75 cm).

## 6. Assemble

For each module:

1. Stand the 4 short strips on edge, notches **up**.
2. Press the 5 long strips onto them, notches **down**, corners included.
3. Dry-fit and check that everything is square and flat.
4. Glue the joints.

Then glue both modules side by side on the back board.

## Using 10.5 x 30 cm boards

Each board holds 5 strips. One module needs two boards:

```sh
python3 dividers.py --board 105    # add your --kerf and --thickness
```

- `module_1_..._board105.svg`: 5 long strips
- `module_2_..._board105.svg`: 4 short strips

Cut each file twice, so **4 boards** for both modules.

## Options

| Option | Default | Meaning |
|---|---|---|
| `--kerf` | 0.2 | burnt width, mm |
| `--thickness` | 6.0 | measured MDF thickness, mm |
| `--clearance` | 0.0 | extra notch width, mm |
| `--height` | 18 | wall height, mm |
| `--board` | 200 | board width, mm (length is 300) |
| `--width` | 197.5 | module width, mm |
| `--length` | 280 | module length, mm (about 295 at most) |
| `--cols` | 4 | cells across one module |
| `--rows` | 3 | cells along one module |

If the parts no longer fit on one sheet, the script writes numbered files
(`..._1_...`, `..._2_...`). Cut all of them once per module.
