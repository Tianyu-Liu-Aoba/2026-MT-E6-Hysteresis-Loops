import time
import numpy as np
import pandas as pd
import cupy as cp
import cupyx.scipy.fft as cufft
import matplotlib.pyplot as plt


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

#Sample properties
rs = 3.15e-3/2 #Metres, radius of the steel core

#Calculated variables
As = np.pi * rs**2 #m^2, cross-sectional area of the steel core

data = pd.read_csv('mild-steel-new_01.csv', index_col='Time', skiprows=[1,2])
#Channel A (Vx) and B (Vy) are both in volts in the mild steel plot
Vx = cp.asarray(data['Channel A'].to_numpy())
Vy = cp.asarray(data['Channel B'].to_numpy())

#Converting into H and B

H = Np * Vx / (Rp * Lp)
B = (Vy * Ri *C) / (Np * As)

