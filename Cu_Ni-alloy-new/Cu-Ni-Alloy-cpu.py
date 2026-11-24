from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Constants
mu0 = 4 * np.pi * 1e-7 # H/m, permeability of free space

# Global Variables
Rp = 2.1035 # Ohms
Rs = 988.9e3 # Ohms
C = 499.95e-9 # Farads
Ri = 14.920e3 # Ohms
Np = 400 # Turns
Ns = 500 # turns
Lp = 4.45e-2 # Metres, length of the primary coil

# Errors
ERp = 2e-4
ERs = 0.1e3
EC = 0.01e-9
ERi = 1
ELp = 0.05e-2
ENp = 1
ENs = 1

# Sample properties
rs = 4.990e-3 / 2 # Metres, radius of the secondary coil
Ers = 0.005e-3 / 2

# Calculated variables
As = np.pi * rs**2 # m^2, cross-sectional area of the steel core

# Errors in the gradient from measurements
var_values = np.array([Rp, Rs, C, Ri, Np, Ns, Lp, rs])
var_errors = np.array([ERp, ERs, EC, ERi, ENp, ENs, ELp, Ers])
powers = np.array([1, 1, 1, 1, 1, 1, 1, 2]) # Powers of the variables


def frac_err(eps, x, power):
    return (power * eps / x)**2


total_frac_err_sqr = np.sum(frac_err(var_errors, var_values, powers))
frac_err_total = np.sqrt(total_frac_err_sqr)

# Import data in batches
folder_path = Path(__file__).parent
files = sorted(folder_path.glob("*.csv"))
batch_size = 5

for i in range(0, len(files), batch_size):
    batch_files = files[i : i + batch_size]

    data = pd.concat(
        [pd.read_csv(file, skiprows=[1, 2]) for file in batch_files],
        ignore_index=True,
    )

    # Channel A (Vx) is in volts; channel B (Vy) is in millivolts.
    Vx_raw = data["Channel A"].to_numpy()
    Vy_raw = data["Channel B"].to_numpy() / 1000

    valid = np.isfinite(Vx_raw) & np.isfinite(Vy_raw)
    Vx = Vx_raw[valid]
    Vy = Vy_raw[valid]

    # Convert into H and B.
    H = Np * Vx / (Rp * Lp)
    B = (Vy * Ri * C) / (Ns * As)

    # Perform a linear fit.
    coeff, error = np.polyfit(H, B, 1, cov=True)
    m = coeff[0]
    c = coeff[1]
    m_err = np.sqrt(error[0, 0] + m * frac_err_total**2)
    print(f"Linear fit: y = ({m} ± {m_err})x + ({c} ± {np.sqrt(error[1, 1])})")

    def linear_fit(x, a, b):
        return a * x + b

    p1 = (H.min(), linear_fit(H.min(), m, c))
    p2 = (H.max(), linear_fit(H.max(), m, c))
    plt.scatter(H, B, s=1, label="Channel B vs Channel A", color="blue")
    plt.axline(p1, p2, label="Linear fit", color="red")

plt.xlabel(r"$H$ ($Am^{-1}$)")
plt.ylabel(r"$B$ ($T$)")
plt.savefig(Path(__file__).parent / "Cu-Ni-alloy-cpu.png", dpi=600)
