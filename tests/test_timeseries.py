
"""
Tests for the Jonswap spectrum implementation.
"""
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
import unittest

# Add the package root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from spectral.jonswap import Jonswap
from time_series.spectrum_to_time_series import SpectrumToTimeSeries
from analysis.zero_crossing_analysis import ZeroCrossingAnalysis

class TestJonswap(unittest.TestCase):
    """Test class for Jonswap spectrum implementation."""
    
    def test_shift_register(self):
        from time_series.shift_register import shift_register_light

        #white_noise = shift_register_light(1, 12)




    def test_timeseries_from_parameters(self):
        """Test Jonswap spectrum generation from Hs and Tp."""
        # Test with typical sea state
        Hs = 3.0  # m
        Tp = 5.0  # s
        
        js = Jonswap(fmin=0.001, fmax=5*(1/Tp), nfreq=5000).from_parameters(Hs=Hs, Tp=Tp, gamma=3.3)

        # Check spectral moments
        m0 = np.trapezoid(js.sf, js.f)
        m1 = np.trapezoid(js.sf * js.f, js.f)
        
        # Check significant wave height (Hm0 = 4 * sqrt(m0))
        #m0 = np.sum(js.sf * js.df * js.f)
        Hm0 = 4 * np.sqrt(m0)
        print(Hm0,Hs)
        waves = SpectrumToTimeSeries(js, 3600,1/5)
        waves.random_phase_method()

        zero_crossing = ZeroCrossingAnalysis(waves.time, waves.eta)
        print(zero_crossing.results['Hs'],Hm0)
        print(zero_crossing.results['Hmax'], Hm0*1.8)
    



if __name__ == "__main__":
    unittest.main()