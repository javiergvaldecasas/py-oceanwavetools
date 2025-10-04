"""
Jonswap spectrum implementation.
"""
import numpy as np
from .spectrum import Spectrum

class Jonswap(Spectrum):
    """
    Jonswap spectrum class for ocean wave spectral analysis.
    """
    def __init__(self, f=None, df=None, fmin=0.04, fmax=2.0, nfreq=256):
        """
        Initialize Jonswap spectrum.
        
        Parameters:
        -----------
        f : array_like, optional
            Frequency array in Hz. If None, will be created using df/fmin/fmax.
        df : float, optional
            Frequency step in Hz. Used if f is None.
        fmin : float, optional
            Minimum frequency in Hz. Used if f is None.
        fmax : float, optional
            Maximum frequency in Hz. Used if f is None.
        nfreq : int, optional
            Number of frequency components. Used if f is None and df is None.
        """
        super().__init__(f=f, df=df, fmin=fmin, fmax=fmax, nfreq=nfreq)
        self.gamma = 3.3  # Default peak enhancement factor
        
    def from_parameters(self, Hs, Tp, gamma=3.3, method="goda"):
        """
        Generate Jonswap spectrum from significant wave height and peak period.
        
        Parameters:
        -----------
        Hs : float
            Significant wave height (Hm0) in meters.
        Tp : float
            Peak period in seconds.
        gamma : float, optional
            Peak enhancement factor. Default is 3.3.
        method : str, optional
            Godas approximation method. Default is 'goda'.

        Returns:
        --------
        self : Jonswap
            Returns self for method chaining.
        """
        if Tp <= 0:
            raise ValueError("Peak period (Tp) must be positive")
            
        if Hs <= 0:
            raise ValueError("Significant wave height (Hs) must be positive")
            
        self.gamma = gamma
        fp = 1.0 / Tp  # peak frequency
        
        # JONSWAP spectrum formula usin GODA aproximation
        f = self.f
        # Avoid division by zero at f=0
        f_safe = np.where(f == 0, 1e-10, f)

        sigma = np.where(f <= fp, 0.07, 0.09) # when f<fp equals 0.07, else 0.09

        if method == "goda":
            p = np.exp(-(((Tp*f_safe-1)**2)/(2*sigma**2)))
            B = 0.0624 * (1.094 - 0.01915 * np.log(gamma)) / (0.230 + 0.0336*gamma - 0.185/(1.9 + gamma))
            S = B * Hs**2 * Tp**(-4) * f_safe**(-5) * np.exp(-1.25*(Tp*f_safe)**(-4)) * gamma**p
        else:
            raise ValueError("Invalid method. Must be 'goda'.")




        self.set_sf(S)

        return self

    # ToDo: Validate this function
    def from_wind(self, wind_speed, fetch_length):
        """
        Generate Jonswap spectrum from wind speed and fetch length.
        
        Parameters:
        -----------
        wind_speed : float
            Wind speed at 10m height in m/s.
        fetch_length : float
            Fetch length in meters.
            
        Returns:
        --------
        self : Jonswap
            Returns self for method chaining.

        g = 9.81  # gravitational acceleration (m/s²)

        # Calculate dimensionless fetch
        X_hat = g * fetch_length / wind_speed**2

        # Calculate peak frequency
        fp_hat = 22 * X_hat**(-0.33)  # dimensionless peak frequency
        Tp = 2 * np.pi * wind_speed / (g * fp_hat)  # peak period in seconds

        # Calculate significant wave height
        Hs_hat = 0.0016 * X_hat**0.5  # dimensionless significant wave height
        Hs = Hs_hat * wind_speed**2 / g  # significant wave height in meters

        # Calculate peak enhancement factor
        if X_hat <= 1e4:
            gamma = 5.0
        elif X_hat >= 1e5:
            gamma = 1.0
        else:
            gamma = 5.0 - 4.0 * (np.log10(X_hat) - 4.0)

        return self.from_parameters(Hs, Tp, gamma)
        """

        return None
