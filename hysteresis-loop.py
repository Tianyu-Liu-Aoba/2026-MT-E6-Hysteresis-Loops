import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

data = pd.read_csv('mild-steel-hysteresis.csv', index_col='Time', skiprows=[1])
channel_a_voltage = data['Channel A'].to_numpy()
channel_b_voltage = data['Channel B'].to_numpy()

#def linear_fit(x, a, b):
#    return a * x + b

valid = np.isfinite(channel_a_voltage) & np.isfinite(channel_b_voltage)
fit_x = channel_a_voltage[valid]
fit_y = channel_b_voltage[valid]
xdata = np.linspace(fit_x.min(), fit_x.max(), 1000)

plt.plot(fit_x, fit_y, label='Channel B vs Channel A', color='blue')

plt.title('Channel B vs Channel A')
plt.xlabel('Channel A (V)')
plt.ylabel('Channel B (V)')
#plt.legend()
plt.grid()
plt.savefig('mu_0_plot.png', dpi=600)
plt.show()
