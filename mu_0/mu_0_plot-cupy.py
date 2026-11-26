import time
import numpy as np
import pandas as pd
import cupy as cp
import matplotlib.pyplot as plt

#This script is GPU accelerated, using cupy to speed up the calculations. CuPy runs best on Nvidia GPUs.
#from cupyx.scipy.optimize import curve_fit
#Constants
mu0 = 4 * np.pi * 1e-7 #H/m, permeability of free space

#Global Variables
Rp = 2.1035 #Ohms
Rs = 988.9e3 #Ohms
C = 499.95e-9 # Farads
Ri = 14.920e3 #Ohms
Np = 400 #Turns
Ns = 500 #turns
Lp = 4.45e-2 #Metres, Length of the primary coil

#Errors
ERp = 2e-4
ERs = 0.1e3
EC = 0.01e-9
ERi = 1
ELp = 0.05e-2
ENp = 1
ENs = 1
ELp = 0.05e-2


#Sample properties
rs = 6.37e-3/2 #Metres, radius of the secondary coil
Ers = 0.01e-3/2

#Calculated variables
As = np.pi * rs**2 #m^2, cross-sectional area of the steel core
data = pd.read_csv('mu_0-new.csv', index_col='Time', skiprows=[1,2])


#Erorrs in the gradient from measurements
var_values = cp.array([Rp, C, Ri, Np, Ns, Lp, rs])
var_errors = cp.array([ERp, EC, ERi, ENp, ENs, ELp, Ers])
powers = cp.array([1, 1, 1, 1, 1, 1, 2]) #powers of the variables in the gradient formula

#Calculating the error
#Defining the error function
def frac_err(eps, x, power):
    return (power * eps / x)**2

total_frac_err_sqr = cp.sum(frac_err(var_errors, var_values, powers))
frac_err_total = cp.sqrt(total_frac_err_sqr).get()

#Channel A (Vx) is in volts, and Channel B (Vy) is in millivolts in the mu_0 plot
Vx_raw = cp.asarray(data['Channel A'].to_numpy())
Vy_raw = cp.asarray(data['Channel B'].to_numpy()/1000)

valid = cp.isfinite(Vx_raw) & cp.isfinite(Vy_raw)
Vx = Vx_raw[valid]
Vy = Vy_raw[valid]
#Converting into H and B

H = Np * Vx / (Rp * Lp)
B = (Vy * Ri *C) / (Ns * As)

H_plot = H.get()
B_plot = B.get()

coeff, error = cp.polyfit(H,B,1,cov=True)
m = coeff[0]
c = coeff[1]
m_plot = m.get()
c_plot = c.get()

m_err = np.sqrt(error[0,0] + (m_plot * frac_err_total)**2)
print(f"Linear fit: y = ({m_plot} ± {m_err})x + ({c_plot} ± {np.sqrt(error[1,1])})")

#print(f"Linear fit: y = ({m})x + ({c})")

def linear_fit(x, a, b):
    return a * x + b

savedata = pd.DataFrame([{'mu_0': m_plot, 'err_mu_0': m_err, 'c': c_plot}, {'err_c': np.sqrt(error[1,1])}])
savedata.to_csv('mu_0-new-results.csv', index=False)

# p1 = (H_plot.min(), linear_fit(H_plot.min(), m_plot, c_plot))
# p2 = (H_plot.max(), linear_fit(H_plot.max(), m_plot, c_plot))
# plt.scatter(H_plot, B_plot, s=1, label='Channel B vs Channel A', color='blue')
# plt.axline(p1, p2, label='Linear fit', color='red')
# #plt.plot(xdata, linear_fit(xdata, m, c), label='Linear fit', color='red')
# #plt.title('Channel B vs Channel A')
# plt.xlabel(r'$H$ ($Am^{-1}$)')
# plt.ylabel(r'$B$ ($T$)')
# #plt.legend()
# #plt.grid()
# plt.savefig('mu_0_plot-new-HB-cupy.png', dpi=600)
# #plt.show()
