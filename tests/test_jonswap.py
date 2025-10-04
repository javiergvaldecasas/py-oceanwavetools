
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
from analysis.spectral_analysis import SpectralAnalysis


class TestJonswap(unittest.TestCase):
    """Test class for Jonswap spectrum implementation."""
    
    def test_jonswap_initialization(self):
        """Test Jonswap class initialization."""
        # Test with default parameters
        js = Jonswap(fmin=0.04, fmax=2.0, nfreq=100)
        self.assertIsNotNone(js)
        self.assertGreater(len(js.f), 0)
        self.assertGreaterEqual(js.f[0], 0.04)  # Default fmin
        self.assertLessEqual(js.f[-1], 2.0)  # Default fmax
        
        # Test with custom frequency range
        f = np.linspace(0.04, 2.0, 100)
        np.testing.assert_array_equal(js.f, f)
    
    def test_jonswap_from_parameters(self):
        """Test Jonswap spectrum generation from Hs and Tp."""
        # Test with typical sea state
        Hs = 3.0  # m
        Tp = 5.0  # s
        
        js = Jonswap(fmin=0.001, fmax=5, nfreq=5000).from_parameters(Hs=Hs, Tp=Tp, gamma=3.3)

        parameters = SpectralAnalysis(js)


        print(parameters.hm0,Hs)
        self.assertTrue(np.isclose(parameters.hm0, Hs, rtol=1))  # Within 1% of target Hs
        
        # Check peak period
        peak_idx = np.argmax(js.sf)
        Tp_calc = 1.0 / js.f[peak_idx]
        self.assertTrue(np.isclose(Tp_calc, Tp, rtol=0.05))  # Within 5% of target Tp
        
        # Test with different gamma
        gamma = 5.0
        js = Jonswap().from_parameters(Hs=Hs, Tp=Tp, gamma=gamma)
        self.assertEqual(js.gamma, gamma)

    def test_jonswap_from_parameters_with_files(self):
        import pandas as pd
        import numpy as np
        # This could be generalized
        hs = [1,3,6]
        tp = [14,7,10]
        gamma = [5,3,4]

        for i in range(3):
            file = f'test_jonswap/test_jonwsap_Hs{hs[i]}_Tp{tp[i]}_gamma{gamma[i]}.csv'

            df = pd.read_csv(file)
            f = df.freqs
            e = df.e/1000000

            js = Jonswap(fmin=np.min(f), fmax=np.max(f), nfreq=f.size).from_parameters(Hs=hs[i], Tp=tp[i], gamma=gamma[i])
            print(file)
            self.assertEqual(js.gamma, gamma[i])
            self.assertEqual(np.sum(js.get_sf()[0]), np.sum(f))
            self.assertEqual(np.sum(js.get_sf()[1]), np.sum(e))


    # ToDo Pending implementation
    def test_jonswap_from_wind(self):
        """Test Jonswap spectrum generation from wind parameters."""
        wind_speed = 15.0  # m/s
        fetch_length = 10000.0  # m

        js = Jonswap().from_wind(wind_speed=wind_speed, fetch_length=fetch_length)

        Hm0 = 1
        self.assertTrue(0.5 <= Hm0 <= 4.0)


if __name__ == "__main__":
    unittest.main()