# Farm Pond Calculus

How much rainwater can a farm pond store, how much soil do you have to dig out, and how much water does the field hold by itself? This model answers all three with triple integrals, then checks each answer in Python.

![Pond cross-section and volume](pond.png)

## Results

| Quantity | Formula | Result |
|---|---|---|
| Pond capacity | $\pi a H^2 / 2$ | 2,827 m³ (about 2.8 million litres) |
| Soil dug out | $\pi a\left(\rho_0 H^2/2 + \rho_1 H^3/6\right)$ | 4,665 tonnes |
| Water in the top metre of soil | $A\thinspace \theta_0\thinspace \lambda\thinspace (1 - e^{-D/\lambda})$ | 4,425 m³ |

The hand-derived formulas and SciPy's numerical integration agree on all three.

## What it shows

- **The soil stores more than the pond.** The top metre of the field holds about 1.6 times as much water.
- **Depth matters most.** Volume grows with the square of depth, so the top metre holds more than half the water.
- **Most of the digging is shallow.** The bowl is wide at the top, so the average depth of the dug soil is 1 m, not 1.5 m.

## How it works

The pond is a round bowl, $z = r^2/a$, so cylindrical coordinates fit it best:

$$V(h) = \int_0^{2\pi}\int_0^{\sqrt{ah}}\int_{r^2/a}^{h} r\thinspace dz\thinspace dr\thinspace d\theta = \frac{\pi a h^2}{2}$$

Soil gets denser with depth, so its mass isn't just volume times density. It has to be added up layer by layer:

$$M = \iiint (\rho_0 + \rho_1 s)\thinspace dV$$

Differentiating the volume gives the water's surface area, $dV/dh = \pi a h$. That links this model to an equation for how the water level changes over time.

## Run it

```bash
pip install -r requirements.txt
python pond.py    # prints the results
python plot.py    # redraws the picture
```

## Limits

The field is 200 m × 100 m, and the values are illustrative rather than measured at a real site. The model ignores seepage through the pond floor.

## Credits

This is the pond and soil part, by Rehaan Kapur, of a five-person Advanced Calculus project at Plaksha University (2026). The maths is from that report. The code here was written with Claude's help to reproduce its checks.
