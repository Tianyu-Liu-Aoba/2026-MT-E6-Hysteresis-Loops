import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

#Global Variables
Rp = 2.1035 #Ohms
Rs = 988.9e3 #Ohms
C = 499.95e-9 # Farads
Ri = 14.920e3 #Ohms
Np = 400 #Turns
Ns = 500 #turns
Lp = 4.45e-2 #Metres, Length of the primary coil

#Sample properties
rs = 3.15e-3/2 #Metres, radius of the steel core

#Calculated variables
As = np.pi * rs**2 #m^2, cross-sectional area of the steel core

data = pd.read_csv('mu_0-new.csv', index_col='Time', skiprows=[1,2])
Vx_raw = data['Channel A'].to_numpy()
Vy_raw = (data['Channel B'].to_numpy())/1000

def linear_fit(x, a, b):
    return a * x + b

valid = np.isfinite(Vx_raw) & np.isfinite(Vy_raw)
Vx = Vx_raw[valid]
Vy = Vy_raw[valid]

H = Np * Vx / (Rp * Lp)
B = (Vy * Ri *C) / (Ns * As)
xdata = np.linspace(H.min(), B.max(), 1000)

popt, pcov = curve_fit(linear_fit, H, B)
a, b = popt
err = np.sqrt(np.diag(pcov))
print(f"Linear fit: y = ({a} ± {err[0]})x + ({b} ± {err[1]})")
print



# plt.scatter(H, B, label='Channel B vs Channel A', color='blue')
# plt.plot(xdata, linear_fit(xdata, a, b), label='Linear fit', color='red')
# plt.title('Channel B vs Channel A')
# plt.xlabel('Channel A (V)')
# plt.ylabel('Channel B (mV)')
# plt.legend()
# plt.grid()
# plt.savefig('mu_0_plot-new-HB.png', dpi=600)
# #plt.show()
