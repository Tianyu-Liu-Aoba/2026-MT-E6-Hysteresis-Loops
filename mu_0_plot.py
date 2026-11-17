import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

data = pd.read_csv('mu_0-new.csv', index_col='Time', skiprows=[1])
channel_a_voltage = data['Channel A'].to_numpy()
channel_b_voltage = data['Channel B'].to_numpy()/1000

def linear_fit(x, a, b):
    return a * x + b

valid = np.isfinite(channel_a_voltage) & np.isfinite(channel_b_voltage)
fit_x = channel_a_voltage[valid]
fit_y = channel_b_voltage[valid]
xdata = np.linspace(fit_x.min(), fit_x.max(), 1000)

popt, pcov = curve_fit(linear_fit, fit_x, fit_y)
a, b = popt
err = np.sqrt(np.diag(pcov))
print(f"Linear fit: y = ({a} ± {err[0]})x + ({b} ± {err[1]})")


plt.scatter(fit_x, fit_y, label='Channel B vs Channel A', color='blue')
plt.plot(xdata, linear_fit(xdata, a, b), label='Linear fit', color='red')
plt.title('Channel B vs Channel A')
plt.xlabel('Channel A (V)')
plt.ylabel('Channel B (mV)')
#plt.legend()
plt.grid()
plt.savefig('mu_0_plot-new.png', dpi=600)
plt.show()
