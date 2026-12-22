"""
Farm pond and soil model: each quantity is found twice, once from the formula
derived by hand and once by integrating numerically with SciPy.

Run:  pip install -r requirements.txt
      python pond.py
"""

from math import exp, pi, sqrt

from scipy.integrate import tplquad

# Illustrative values, not measurements from a real site
a = 200.0         # bowl shape constant (m): the pond surface is z = r^2 / a
H = 3.0           # maximum pond depth (m)
RHO0 = 1600.0     # soil density at the surface (kg/m^3)
RHO1 = 50.0       # increase in density per metre of depth (kg/m^4)
THETA0 = 0.35     # fraction of water in the soil at the surface
LAM = 1.0         # depth over which soil moisture decays (m)
D = 1.0           # root-zone depth (m)
LX, LY = 200.0, 100.0   # field size (m)


# ---- Formulas derived by hand ----
def pond_volume(h):
    """Water in the pond when it is h metres deep."""
    return pi * a * h**2 / 2


def surface_area(h):
    """Area of the water surface. This is also dV/dh."""
    return pi * a * h


def dug_soil_mass():
    """Mass of soil removed, with density rising with depth."""
    return pi * a * (RHO0 * H**2 / 2 + RHO1 * H**3 / 6)


def soil_water():
    """Water held in the root zone, with moisture falling with depth."""
    return LX * LY * THETA0 * LAM * (1 - exp(-D / LAM))


# ---- The same quantities as triple integrals ----
# tplquad integrates the first argument of the function first.
def pond_volume_numeric(h):
    # cylindrical coordinates: dV = r dz dr dtheta
    return tplquad(lambda z, r, t: r, 0, 2 * pi, 0, sqrt(a * h),
                   lambda t, r: r**2 / a, lambda t, r: h)[0]


def dug_soil_mass_numeric():
    # s is depth below ground; a point on the bowl at radius r is at depth H - r^2/a
    return tplquad(lambda s, r, t: (RHO0 + RHO1 * s) * r, 0, 2 * pi, 0, sqrt(a * H),
                   lambda t, r: 0, lambda t, r: H - r**2 / a)[0]


def soil_water_numeric():
    return tplquad(lambda s, y, x: THETA0 * exp(-s / LAM), 0, LX, 0, LY,
                   lambda x, y: 0, lambda x, y: D)[0]


def main():
    rows = [
        ("Pond capacity (m^3)", pond_volume(H), pond_volume_numeric(H)),
        ("Soil dug out (kg)", dug_soil_mass(), dug_soil_mass_numeric()),
        ("Water in field soil (m^3)", soil_water(), soil_water_numeric()),
    ]
    print(f"{'Quantity':<28}{'By hand':>16}{'SciPy':>16}")
    for name, hand, numeric in rows:
        print(f"{name:<28}{hand:>16,.2f}{numeric:>16,.2f}")
    print(f"\nPond width at the rim:       {2 * sqrt(a * H):.1f} m")
    print(f"Water surface when full:     {surface_area(H):,.0f} m^2")
    print(f"Mean depth of the dug soil:  {(dug_soil_mass() / pond_volume(H) - RHO0) / RHO1:.2f} m")


if __name__ == "__main__":
    main()
