import numpy as np
import scipy.optimize as opt


G = 9.81

def _dispersion_equation(k, h, f):
    return (2 * np.pi * f)**2 - G * k * np.tanh(k * h)


def dispersion_equation(k,depth, frequency ):

    s = np.zeros_like(frequency)
    for i, f in enumerate(frequency):
        x0 = 1.0  # condición inicial
        root, info, ier, msg = opt.fsolve(_dispersion_equation, x0, args=(depth, f), full_output=True)
        if ier == 1:  # convergió
            s[i] = abs(root[0])
        else:
            print(f"No converge para f={f}: {msg}")
    return s
