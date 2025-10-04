import numpy as np
import xarray as xr
import matplotlib.pyplot as plt

class Spectrum:

    def __init__(self, f=None, df=None, fmin=None, fmax=None, sf=None, nfreq=None):
        """ Provide either f or df. sf optional. If df, provide fmin and fmax"""
        if f is None and df is None and nfreq is None:
            raise ValueError("Provide either f, df or nfreq")
        if f is not None and df is not None:
            raise ValueError("Provide either f or df, not both")
        if sf is not None and (f is None and df is None):
            raise ValueError("Provide either f or df, not both")
        
        if df is not None and (fmin is None or fmax is None):
            raise ValueError("Provide fmin and fmax if df is provided")
        
        if df is not None:
            f = np.arange(fmin, fmax, df)
        elif nfreq is not None:
            f = np.linspace(fmin,fmax, nfreq)
        else:
            f = np.array(f)



        # Initialize parameters
        self.sf = None
        self.f = None
        self.phase = None
        self.fmin = None
        self.fmax = None
        self.nf = None
        self.df = None

        self.set_f(f)
        self.set_sf(sf)



       
    def __str__(self):
        return f"Spectrum(f={self.f}, sf={self.sf})"

    
    def set_sf(self, sf):
        # Check sf is numpy array  
        if sf is not None:
            sf = np.array(sf)
        self.sf = sf
    
    def set_f(self, f):
        self.f = f
        self.fmin = f[0]
        self.fmax = f[-1]
        self.nf = f.size
        self.df = np.diff(f)[0]

    def get_sf(self):
        return self.f, self.sf



    def plot_energy_spectrum(self):
        plt.plot(self.f,self.sf)
        plt.show()
        