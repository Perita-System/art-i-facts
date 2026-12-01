# art-i-facts

Generative art made with Python, mathematics and a bit of patience. Each piece is a small program: the image is what the code leaves behind.

## Pieces

### Golden spiral galaxy

![Golden spiral galaxy](golden-spiral/spiral.png)

A small piece of generative art built from elementary linear algebra in Python.

#### How it works

1. **Base shape.** A unit circle is sampled at 1001 points and stored as an array of row vectors.
2. **Deformation.** A diagonal matrix turns the circle into an ellipse.
3. **Scaling.** Each new ellipse is scaled by a power of the golden ratio, φ = (1 + √5) / 2.
4. **Rotation.** Each ellipse is rotated by a slightly larger angle than the previous one.
5. **Composition.** The transformations are composed by matrix multiplication (`xy @ S @ R`), and the 60 resulting ellipses are drawn with translucent fills, from largest to smallest, so that their overlaps form a spiral.

The whole image comes from three 2 × 2 matrices applied repeatedly: deformation, scaling and rotation.

#### Run it

```bash
pip install -r requirements.txt
cd golden-spiral
python spiral.py
```

The script saves `spiral.png` and shows it on screen.

#### Ideas to explore

- Change `rotation` or the exponent in `scale` to tighten or loosen the spiral.
- Replace the colour ramp to explore other palettes.
- Use a non-diagonal deformation matrix (a shear) to break the symmetry.


## Author

Ángel Salazar Herrero
