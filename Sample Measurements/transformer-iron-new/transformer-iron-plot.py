import time
from pathlib import Path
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
C = 449.95e-9 # Farads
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


#Sample properties
a = 0.67e-3 #Metres
b = 4.500e-3 #Metres, the secondary coil is a cuboid
era = 0.005e-3/2
erb = 0.005e-3/2

#Calculated variables
As = a * b #m^2, cross-sectional area of the steel core



#Erorrs in the gradient from measurements
var_values = cp.array([Rp, C, Ri, Np, Ns, Lp, a, b])
var_errors = cp.array([ERp, EC, ERi, ENp, ENs, ELp, era, erb])
powers = cp.array([1, 1, 1, 1, 1, 1, 1, 1]) #powers of the variables in the gradient formula

#Calculating the error
#Defining the error function
def frac_err(eps, x, power):
    return (power * eps / x)**2

total_frac_err_sqr = cp.sum(frac_err(var_errors, var_values, powers))
frac_err_total = cp.sqrt(total_frac_err_sqr).get()
print(f"Total fractional error: {frac_err_total}")
#data = pd.read_csv('mu_0-new.csv', index_col='Time', skiprows=[1,2])

#Importing data
folder_path = Path(__file__).resolve().parent
files = sorted(folder_path.glob("transformer-iron-new_*.csv"))
batch_size = 1

#Initialising lists to store the results
area_results = cp.array([])
#Results for the regression line and errors
m_results = cp.array([])
c_results = cp.array([])
reg_err_results = cp.array([])

m2_results = cp.array([])
c2_results = cp.array([])
reg_err_results2 = cp.array([])

m3_results = cp.array([])
c3_results = cp.array([])
reg_err_results3 = cp.array([])

m4_results = cp.array([])
c4_results = cp.array([])
reg_err_results4 = cp.array([])

for i in range(0, len(files), batch_size):
    batch_files = files[i : i + batch_size]

    data = pd.concat(
        [pd.read_csv(f, skiprows=[1,2]) for f in batch_files],
        ignore_index=True,
    )

    #Channel A (Vx) is in volts, and Channel B (Vy) is in millivolts in the mu_0 plot
    Vx_raw = cp.asarray(pd.to_numeric(data['Channel A'], errors='coerce').to_numpy())
    Vy_raw = cp.asarray(pd.to_numeric(data['Channel B'], errors='coerce').to_numpy()/1000)
    time_raw = cp.asarray(pd.to_numeric(data['Time'], errors='coerce').to_numpy()/1000)

    valid = cp.isfinite(Vx_raw) & cp.isfinite(Vy_raw)
    Vx = Vx_raw[valid]
    Vy = Vy_raw[valid]
    time = time_raw[valid]

    #Converting into H and B
    H = Np * Vx / (Rp * Lp)
    B = (Vy * Ri *C) / (Ns * As)

    #Shoelace formula to find the area in the B_H loop
    #Using FTT to find the frequency of H
    fs = 4.464286e6  # Sample rate
    fft_1d = cp.fft.rfft(H - cp.mean(H))
    freqs = cp.fft.rfftfreq((H-cp.mean(H)).shape[0], d=1.0 / fs)
    peak_index = cp.argmax(cp.abs(fft_1d))
    peak_freq = freqs[peak_index]

    #Calculating the time step
    dt = (cp.max(time) - cp.min(time)) / (len(time)-1)
    smp_per_cycle = round((1/(dt * peak_freq)).item())
    num_cycles = len(time) // smp_per_cycle

    #Reshape the arrrays to contain only complete cycles
    #Shoelace formula 2*area = sum(x1y2-x2y1))
    H_cycles = H[:num_cycles * smp_per_cycle].reshape(num_cycles, smp_per_cycle)
    B_cycles = B[:num_cycles * smp_per_cycle].reshape(num_cycles, smp_per_cycle)

    H_next = cp.roll(H_cycles, -1, axis=1)
    B_next = cp.roll(B_cycles, -1, axis=1)

    area = cp.abs(cp.sum(H_cycles * B_next - H_next * B_cycles, axis=1) / 2)
    #print(area)
    area_results = cp.append(area, area_results)

    #Defining the region of linear fit from eyeballing the plot
    H1_min = 1000.0
    H1_max = 5000.0
    B1_min = -0.5
    B1_max = 1.0
    filter1 = (H >= H1_min) & (H <= H1_max) & (B >= B1_min) & (B <= B1_max)
    H1_fit = H[filter1]
    B1_fit = B[filter1]

    H2_min = -5000.0
    H2_max = -1000.0
    B2_min = -1.0
    B2_max = 1.0
    filter2 = (H >= H2_min) & (H <= H2_max) & (B >= B2_min) & (B <= B2_max)
    H2_fit = H[filter2]
    B2_fit = B[filter2]

    # Perform a linear fit on the fist linear region
    coeff, error = cp.polyfit(H1_fit,B1_fit,1,cov=True)
    m = coeff[0]
    c = coeff[1]
    m_results = cp.append(m, m_results)
    c_results = cp.append(c, c_results)
    reg_err = error[0,0]
    reg_err_results = cp.append(reg_err, reg_err_results)

    H3_min = 10000.0
    H3_max = 22000.0
    B3_min = 1.50
    B3_max = 2.00
    filter3 = (H >= H3_min) & (H <= H3_max) & (B >= B3_min) & (B <= B3_max)
    H3_fit = H[filter3]
    B3_fit = B[filter3]

    H4_min = -22000.0
    H4_max = -10000.0
    B4_min = -2.00
    B4_max = -1.50
    filter4 = (H >= H4_min) & (H <= H4_max) & (B >= B4_min) & (B <= B4_max)
    H4_fit = H[filter4]
    B4_fit = B[filter4]

    #And the second linear region...
    coeff2, error2 = cp.polyfit(H2_fit,B2_fit,1,cov=True)
    m2 = coeff2[0]
    c2 = coeff2[1]
    m2_results = cp.append(m2, m2_results)
    c2_results = cp.append(c2, c2_results)
    reg_err2 = error2[0,0]
    reg_err_results2 = cp.append(reg_err2, reg_err_results2)

    #And the third linear region...
    coeff3, error3 = cp.polyfit(H3_fit,B3_fit,1,cov=True)
    m3 = coeff3[0]
    c3 = coeff3[1]
    m3_results = cp.append(m3, m3_results)
    c3_results = cp.append(c3, c3_results)
    reg_err3 = error3[0,0]
    reg_err_results3 = cp.append(reg_err3, reg_err_results3)

    #And the fourth linear region...
    coeff4, error4 = cp.polyfit(H4_fit,B4_fit,1,cov=True)
    m4 = coeff4[0]
    c4 = coeff4[1]
    m4_results = cp.append(m4, m4_results)
    c4_results = cp.append(c4, c4_results)
    reg_err4 = error4[0,0]
    reg_err_results4 = cp.append(reg_err4, reg_err_results4)

    #Only Commenting out these lines for plotting.
    H_plot = H.get()
    B_plot = B.get()

    plt.scatter(H_plot, B_plot, s=1, label='Channel B vs Channel A', color='blue')
    
    cp.cuda.get_current_stream().synchronize()
    cp.get_default_memory_pool().free_all_blocks()

#Presenting the results on the loop
print("Mean area of B-H loop:", cp.mean(area_results).get())
print("Standard error of the mean area of B-H loop:", (cp.std(area_results)/cp.sqrt(len(area_results))).get())

#Carrying out the error calculation for the gradient and y-intercept
m_final = cp.mean(m_results)
c_final = cp.mean(c_results)
reg_err_final = cp.mean(reg_err_results)
err_m = cp.sqrt(reg_err_final + (m_final.item() * frac_err_total)**2)
err_c = cp.sqrt((cp.std(c_results)/cp.sqrt(len(c_results)))**2 + frac_err_total**2)

m_final2 = cp.mean(m2_results)
c_final2 = cp.mean(c2_results)
reg_err_final2 = cp.mean(reg_err_results2)
err_m2 = cp.sqrt(reg_err_final2 + (m_final2.item() * frac_err_total)**2)
err_c2 = cp.sqrt((cp.std(c2_results)/cp.sqrt(len(c2_results)))**2 + frac_err_total**2)

m_final3 = cp.mean(m3_results)
c_final3 = cp.mean(c3_results)
reg_err_final3 = cp.mean(reg_err_results3)
err_m3 = cp.sqrt(reg_err_final3 + (m_final3.item() * frac_err_total)**2)
err_c3 = cp.sqrt((cp.std(c3_results)/cp.sqrt(len(c3_results)))**2 + frac_err_total**2)

m_final4 = cp.mean(m4_results)
c_final4 = cp.mean(c4_results)
reg_err_final4 = cp.mean(reg_err_results4)
err_m4 = cp.sqrt(reg_err_final4 + (m_final4.item() * frac_err_total)**2)
err_c4 = cp.sqrt((cp.std(c4_results)/cp.sqrt(len(c4_results)))**2 + frac_err_total**2)

mplot = m_final.item()
cplot = c_final.item()

print(f"m = {m_final.get()} ± {err_m.get()}")
print(f"mu = {m_final.get()/mu0} ± {err_m.get()/mu0}")
print(f"c = {c_final.get()} ± {err_c.get()}")
print(f"m2 = {m_final2.get()} ± {err_m2.get()}")
print(f"mu2 = {m_final2.get()/mu0} ± {err_m2.get()/mu0}")
print(f"c2 = {c_final2.get()} ± {err_c2.get()}")

def linear_fit(x, a, b):
    return a * x + b

p1 = (H1_min, linear_fit(H1_min, mplot, cplot))
p2 = (H1_max, linear_fit(H1_max, mplot, cplot))
p3 = (H2_min, linear_fit(H2_min, m_final2.get(), c_final2.get()))
p4 = (H2_max, linear_fit(H2_max, m_final2.get(), c_final2.get()))
p5 = (H3_min, linear_fit(H3_min, m_final3.get(), c_final3.get()))
p6 = (H3_max, linear_fit(H3_max, m_final3.get(), c_final3.get()))
p7 = (H4_min, linear_fit(H4_min, m_final4.get(), c_final4.get()))
p8 = (H4_max, linear_fit(H4_max, m_final4.get(), c_final4.get()))
plt.axline(p1, p2, label='Linear fit', color='red')
plt.axline(p3, p4, label='Linear fit', color='orange')
plt.axline(p5, p6, label='Linear fit', color='pink')
plt.axline(p7, p8, label='Linear fit', color='pink')
#plt.title('Channel B vs Channel A')
plt.xlabel(r'$H$ ($Am^{-1}$)')
plt.ylabel(r'$B$ ($T$)')
# plt.legend()
# plt.grid()
plt.savefig('Transformer-iron.png', dpi=600)
# #plt.show()

savedata = pd.DataFrame({
    'area': [cp.mean(area_results).get()],
    'std_area': [(cp.std(area_results)/cp.sqrt(len(area_results))).get()],
    'mu': [m_final.get()/mu0],
    'mu_err': [err_m.get()/mu0],
    'c': [c_final.get()],
    'mu2': [m_final2.get()/mu0],
    'mu2_err': [err_m2.get()/mu0],
    'c2': [c_final2.get()],
    'mu3': [m_final3.get()/mu0],
    'mu3_err': [err_m3.get()/mu0],
    'c3': [c_final3.get()],
    'c3_err': [err_c3.get()],
    'm4': [m_final4.get()],
    'mu4': [m_final4.get()/mu0],
    'mu4_err': [err_m4.get()/mu0],
    'c4': [c_final4.get()],
    'c4_err': [err_c4.get()]
})

savedata.to_csv('Transformer-iron-results.csv', index=False)