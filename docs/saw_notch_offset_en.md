---
title: MAC540 — Saw Notch Offset Matrix
lang: en
pdf: mac540-saw-notch-offset-en.pdf
---

# MAC540 — Saw Notch Offset Matrix

<div class="document-tools" markdown="1">
[Türkçe](saw_notch_offset_tr.md) · **[Download PDF](downloads/mac540-saw-notch-offset-en.pdf)**
</div>

This guide explains how the faces of notches cut with the 500 mm saw on the MAC540 are adjusted with the offset matrix in the post processor (PP). It is written for service personnel.

Applies to: **PP 27.1-sc and later.** The cnc file header shows `PP-Ver. 27.1-sc`.

## 1. Purpose

- Notch faces cut with the 500 mm saw can shift by a few tenths of a millimetre because of small misalignments in the machine.
- The PP adds an offset to each notch according to the saw angle (A/C). This brings the face to its intended position.
- Notch = the camQuix operation type **Notch**.
- Not affected: end cuts (full cuts), full cuts between parts, milling operations and the 140 mm disc.

## 2. Top view

![Top view of the profile: notches at the front and rear corners of the head and tail ends, X face, Y face and overrun slit](images/notch_top_view_en.svg)

| Term | Meaning |
| --- | --- |
| Head / tail end | The two ends of the profile. Head = low X side, tail = high X side. |
| Front / rear | Front = low Y side (Y = 0). Rear = high Y side. |
| X face | Notch face perpendicular to the X axis. It sets the notch length (X measure). |
| Y face | Notch face perpendicular to the Y axis. It sets the notch depth (Y measure). |
| Overrun slit | Thin slit left where the two cuts run past each other at the corner. It can occur in two directions at each corner: X direction and Y direction. |
| Corner notch | Rectangular notch cut out of a profile corner: one X face and one Y face. The drawing in section 2. |
| Step | Step cut from the top at a profile end: one X face and one top horizontal cut (A = 0). |

## 3. The matrix

The matrix is at the top of the PP script (`sawNotchOffsets`). Each row is one angle:

```
[A, C, dX, dY, dZ, side, type]
```

| Field | Meaning |
| --- | --- |
| A, C | The A and C values in the notch's `#CS ON [x,y,z,A,0,C]` line in the cnc file. |
| dX, dY, dZ | Offset added to the notch start point (mm). dZ is 0 for corner notches; on the top horizontal cut of a step (A = 0) it sets the step depth. |
| side | 0 = front + rear, 1 = front only, 2 = rear only. |
| type | 0 = all, 1 = corner notch only, 2 = step only. 0 if omitted. |

Rules:

- Angles that are equivalent over 360° count as the same: C 90 = C −270.
- An angle that is not in the matrix gets offset 0.
- If the same angle (with the same side and type) appears in two rows, the **upper row** wins.
- Front / rear: if the notch Y position is less than half the profile width, it is front; otherwise rear.
- The PP tells corner notch and step apart by itself (from the direction of the cut line in camQuix). If it cannot (angled cut), the **upper corner row** wins.
- Decimal separator is a **point**: `0.25`. Do not use a comma; a comma splits the value.
- Rows are separated by commas, **no comma after the last row**.
- If there is a syntax error, camQuix reports "Error in Post Processor" and writes no NC.

## 4. Which row controls which face

| Corner / face | A | C | side | Component adjusted |
| --- | --- | --- | --- | --- |
| Head X face (front / rear) | 90 | −90 | 1 / 2 | dX (face), dY (Y-direction slit) |
| Tail X face (front / rear) | 90 | −270 | 1 / 2 | dX (face), dY (Y-direction slit) |
| Head-rear Y face | 90 | −180 | 0 | dY (face), dX (X-direction slit) |
| Head-front Y face | −90 | −180 | 0 | dY (face), dX (X-direction slit) |
| Tail-front Y face | 90 | 0 | 0 | dY (face), dX (X-direction slit) |
| Tail-rear Y face | −90 | 0 | 0 | dY (face), dX (X-direction slit) |

Corner notch rows have type 1. Step rows:

| Step face | A | C | side | type | Component adjusted |
| --- | --- | --- | --- | --- | --- |
| Head X face | 90 | −90 | 0 | 2 | dX (face) |
| Tail X face | 90 | −270 | 0 | 2 | dX (face) |
| Head top horizontal cut | 0 | −90 | 0 | 0 | dZ (step depth) |
| Tail top horizontal cut | 0 | −270 | 0 | 0 | dZ (step depth) |

X faces are cut with the same A/C at the front and at the rear. That is why front and rear need two separate rows (side 1 and 2).

The X face of a step is also cut with the same A/C as the X face of a corner notch. Without the type column the step takes the corner notch X offset and its X face moves by about 1 mm (corner offsets are around ±1 mm). That is why the step X face needs its own row (type 2).

Example matrix (values from one machine after adjustment; **example only**, every machine is set by measuring):

```
sawNotchOffsets = [
//    A     C      dX     dY    dZ  side type
    [ 90, -180, -0.13,  1.00, 0.0, 0, 1],   // head-rear Y face (corner)
    [-90, -180, -0.15, -0.85, 0.0, 0, 1],   // head-front Y face (corner)
    [ 90,    0,  0.25, -0.70, 0.0, 0, 1],   // tail-front Y face (corner)
    [-90,    0,  0.35,  1.25, 0.0, 0, 1],   // tail-rear Y face (corner)
    [ 90,  -90, -0.95,  0.00, 0.0, 1, 1],   // head X face front (corner)
    [ 90,  -90, -0.95,  0.20, 0.0, 2, 1],   // head X face rear (corner)
    [ 90, -270,  1.00,  0.00, 0.0, 1, 1],   // tail X face front (corner)
    [ 90, -270,  1.17,  0.35, 0.0, 2, 1],   // tail X face rear (corner)
    [ 90,  -90,  0.00,  0.00, 0.0, 0, 2],   // head X face (step)
    [ 90, -270,  0.00,  0.00, 0.0, 0, 2],   // tail X face (step)
    [  0,  -90,  0.00,  0.00, 0.0, 0, 0],   // head top horizontal cut (step)
    [  0, -270,  0.00,  0.00, 0.0, 0, 0]    // tail top horizontal cut (step)
];
```

## 5. Measuring

- Use a caliper.
- Measure on the **flat part** of the notch face, away from the overrun slit, about 10 mm from the corner.
- Take two measurements at each corner:

| Measure | From – to |
| --- | --- |
| X (notch length) | From the part end to the X face. |
| Y (notch depth) | From the front face at a front corner, from the rear face at a rear corner, to the Y face. |
| Step X | From the part end to the X face of the step. |
| Step depth | From the top face of the profile to the horizontal face of the step. |

- **Deviation** = measured − nominal. Nominal is the notch dimension in the cnc file.
- **Profile width:** the Y depth of a rear corner is measured from the rear face, while the machine cuts from the front fence. If the profile is wider or narrower than nominal, the Y deviation of both rear corners shifts together by the same amount. If both rear Y values deviate together and the front Y values are correct, measure the profile width with a caliper first; if the difference comes from the profile, do not change the matrix.
- **Slit** = value measured at the corner − value measured on the flat face (slit length in that direction).

## 6. Correction rules

| What was measured | Which row | New value |
| --- | --- | --- |
| Head X face deviation | Head X face (side 1 / 2), dX | old dX − X deviation |
| Tail X face deviation | Tail X face (side 1 / 2), dX | old dX + X deviation |
| Front corner Y face deviation | Y face of that corner, dY | old dY − Y deviation |
| Rear corner Y face deviation | Y face of that corner, dY | old dY + Y deviation |
| X-direction slit, head corner | Y face of that corner, dX | old dX − slit |
| X-direction slit, tail corner | Y face of that corner, dX | old dX + slit |
| Y-direction slit, front corner | X face of that corner (side 1), dY | old dY − slit |
| Y-direction slit, rear corner | X face of that corner (side 2), dY | old dY + slit |
| Step head X face deviation | Head X step (type 2), dX | old dX − X deviation |
| Step tail X face deviation | Tail X step (type 2), dX | old dX + X deviation |
| Step depth deviation (that end) | Top horizontal cut of that end (A 0), dZ | old dZ + depth deviation |

- X-direction slit: the Y-face cut has run past the X face.
- Y-direction slit: the X-face cut has run past the Y face.
- dZ positive = the horizontal cut moves up and the step gets shallower. If the step is too deep (positive deviation), increase dZ.
- The component of a row that is parallel to its face does not move the face; it only changes where the cut ends at the corner.
- **Moving a face changes the slit at that corner by the same amount.** Example: if you move the tail X face 0.17 mm towards the end with dX, the Y-face cut stays where it was, so an X-direction slit of about 0.17 mm opens at that corner. Correct the other row of that corner (here the dX of the Y-face row) by the same amount together with the face correction, or check the slit at the next measurement.

Caution:

- **Do not take the slit below zero.** If the two cuts do not meet at the corner, the scrap block does not break off. Leave a 0–0.05 mm slit. After the change, check that the scrap breaks off cleanly.
- Measurements vary by ±0.1 mm from one run to the next. **Do not try to correct deviations below 0.1 mm.**
- Change only the rows of the corners you have measured, one round at a time.

> **Worked example**
>
> Nominal notch: 30 × 30 mm. Tail-rear corner measured:
>
> - X, on the flat face: 30.17 mm → deviation +0.17 mm.
> - Y, on the flat face: 30.10 mm; Y, at the corner: 30.45 mm → Y-direction slit = 30.45 − 30.10 = 0.35 mm.
>
> Tail X face → new dX = old dX + deviation = 1.00 + 0.17 = **1.17**.
>
> Y-direction slit at a rear corner → dY of the tail X face rear row = old dY + slit = 0.00 + 0.35 = **0.35**.
>
> Row (A 90, C −270, side 2): `[90, -270, 1.17, 0.35, 0.0, 2]`

## 7. Procedure

1. Back up `C:\ProgramData\camProx\Machpar\MAC540.pp` to a folder outside `Machpar`, with the date in the file name (e.g. `C:\ProgramData\camProx\PP_Backup\MAC540_2026-12-10.pp`).
2. Before the change, keep the cnc file of the job you measured (for comparison).
3. Open `MAC540.pp` in the camProx PP editor. The editor is password protected; the password is held by the service department.
4. Edit the `sawNotchOffsets` rows. Use a decimal point; no comma after the last row. When adding a row, write all 7 values (including side and type).
5. Save.
6. Close and reopen camQuix.
7. Post the job again.
8. Check the cnc file:
    - The header must show `PP-Ver. 27.1-sc`.
    - In the `#CS ON` line of the notch you changed, X/Y = nominal + offset. The difference from the old cnc must equal your change in the matrix.
    - The end cut lines must be unchanged.
9. Cut and measure. Repeat from section 5 if needed.

**Rollback:** copy the backup back into the `Machpar` folder as `MAC540.pp`, then close and reopen camQuix.

## 8. Limitations

- If the profile is posted turned over (Turn) in camQuix, front and rear can swap. In that case check in the cnc file that the rear X face offset goes to the correct notch.
- If the profile width cannot be read, no front / rear distinction is made; the **upper row** for that angle wins.
- The type column came with the 2026-12-10 version. Old rows with 6 values still work (type = 0, applied to both corner notches and steps).
- Values can vary by ±0.1–0.2 mm with the profile and notch length. Measure the first cut of a different profile.
