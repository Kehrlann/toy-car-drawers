# Toy car dividers

![The finished wooden tray, filled with 24 toy cars](media/IMG_9859.jpg)

*The original tray, made with a radial saw. This project is its laser-cut version.*

Laser-cut SVG files for an egg-crate tray that stores toy cars, designed for a
small CO₂ laser (OMTech K40+, 20 × 30 cm cutting area).

Two identical modules sit side by side on a back board, giving a **39.5 × 28 cm**
tray with **24 compartments**.

**➡️ To build one, follow the [instructions](instructions.md).**

> [!WARNING]
> The included SVGs assume a **0.2 mm kerf** and **6 mm MDF**. Neither has been
> measured. Run the kerf and fit tests before cutting a full module.

## The original: made with a radial saw

This project was originally made by hand: wooden strips, notched with a radial
saw so that they slot into each other, then glued on a back board. The files here
reproduce that half-lap design for a laser cutter.

| Notching the strips | Assembling the grid |
|---|---|
| ![Notched strips on a table with a file and sanding tools](media/IMG_0069.jpg) | ![Partly assembled tray next to loose notched strips](media/IMG_0072.jpg) |

![The finished tray seen from the front](media/IMG_9860.jpg)

## Quick start

Requires Python 3, with no other dependencies.

```sh
python3 dividers.py                              # 20 × 30 cm boards
python3 dividers.py --board 105                  # 10.5 × 30 cm boards
python3 dividers.py --kerf 0.25 --thickness 5.9  # your own measurements
```

## Files

| File | Contents |
|---|---|
| [`instructions.md`](instructions.md) | measuring, testing, cutting and assembly |
| [`dividers.py`](dividers.py) | generates all the SVG files |
| [`media/`](media) | photos of the original tray |
| [`module_kerf0.2.svg`](module_kerf0.2.svg) | one module on a 20 × 30 cm board |
| [`module_1_kerf0.2_board105.svg`](module_1_kerf0.2_board105.svg) | long strips, 10.5 × 30 cm board |
| [`module_2_kerf0.2_board105.svg`](module_2_kerf0.2_board105.svg) | short strips, 10.5 × 30 cm board |
| [`test_kerf.svg`](test_kerf.svg) | kerf measurement |
| [`test_fit.svg`](test_fit.svg) | joint test |

## Design

| | |
|---|---|
| Module size | 197.5 × 280 mm |
| Compartments per module | 4 × 3, each about 42 × 85 mm |
| Wall height | 18 mm |
| Parts per module | 5 long strips (280 mm), 4 short strips (197.5 mm) |
| Joints | half-lap notches, including corners and T joints |
| Middle wall | 12 mm, as the two module walls touch |

The design is split in
two modules to fit the laser bed. The back board is not part of this project.

### How the files are generated

- Units are millimetres. Cut lines are pure red (`#ff0000`), 0.1 mm, no fill.
- **Kerf is already compensated**, so set no offset in the laser software.
- Neighbouring strips **share a cut line**, which shortens a module on a full
  board from 5.1 m to 3.4 m of cutting.
- Notches are 0.1 mm deeper than half the wall height so joints sit flush.

Change the script or its [options](instructions.md#options) and rerun it rather
than editing the SVGs by hand.

## Status

14 modules are needed.

- [ ] Measure the kerf (a rough estimate by eye was 1 mm)
- [ ] Measure the material thickness
- [ ] Check the joint fit
- [ ] Choose the material: 6 mm MDF cuts but is slow; 3 mm poplar plywood is a
      candidate, not yet tested
- [ ] Confirm the total width of 39.5 cm
- [ ] Check that the widest car fits a compartment
