import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

data = pd.read_csv('mild-steel-new-single.csv', index_col='Time', skiprows=[1])
channel_a_voltage = data['Channel A'].to_numpy()
channel_b_voltage = data['Channel B'].to_numpy()

Np = 400
L = 0.0445
Rp = 2.1035
Ri = 14920
ns = 500
rcoil = 3.15/2 * 0.001
C = 449.95e-9
As = np.pi * rcoil**2
#As = 0.67e-3 * 4.5e-3 #Transformer iron core cross-sectional area
H = channel_a_voltage * Np / (L * Rp)
B = channel_b_voltage * Ri * C / (ns * As)

plt.scatter(H, B, label='H vs B',s=1, color='blue')

plt.title('Applied Magnetic Field vs Induced Magnetic Flux Density')
plt.xlabel('H Applied')
plt.ylabel('B induced')
#plt.legend()
plt.grid()
plt.savefig('mild-steel-scatter.png', dpi=300)
#plt.show()
