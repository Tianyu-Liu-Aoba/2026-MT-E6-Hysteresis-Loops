import pandas as pd
import numpy as np

data = pd.read_csv('Transformer-iron-results.csv')

mu1 = data['mu'].to_numpy()[0]
err_mu1 = data['mu_err'].to_numpy()[0]
mu2 = data['mu2'].to_numpy()[0]
err_mu2 = data['mu2_err'].to_numpy()[0]
mu3 = data['mu3'].to_numpy()[0]
err_mu3 = data['mu3_err'].to_numpy()[0]
mu4 = data['mu4'].to_numpy()[0]
err_mu4 = data['mu4_err'].to_numpy()[0]


mu = (mu1 + mu2)/2
err_mu = np.sqrt(err_mu1**2 + err_mu2**2)/np.sqrt(2)
mu_sat = (mu3 + mu4)/2
err_mu_sat = np.sqrt(err_mu3**2 + err_mu4**2)/np.sqrt(2)
print(f"mu = {mu} ± {err_mu}")
print(f"mu_sat = {mu_sat} ± {err_mu_sat}")