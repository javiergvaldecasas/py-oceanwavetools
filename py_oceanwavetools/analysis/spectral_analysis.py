import numpy as np

from spectral.spectrum import Spectrum


class SpectralAnalysis:


    def __init__(self, spectrum, frequency=None, energy=None, smooth_factor=None):

        self.hm0 = None
        self.tp = None

        self.smooth_factor = smooth_factor

        if spectrum is not None and isinstance(spectrum, Spectrum):
            frequency = spectrum.f
            energy = spectrum.sf

        self.set_data(frequency, energy)

        self.get_spectral_parameters()

    def set_data(self,frequency, energy):
        self.frequency = frequency
        self.energy = energy

    def set_smooth_factor(self, smooth_factor):
        self.smooth_factor = smooth_factor

    def get_spectral_parameters(self):

        energy = self.energy
        if self.smooth_factor is not None:
            energy = np.convolve(energy, np.ones(self.smooth_factor)/self.smooth_factor, mode='same')

        m0 = np.trapezoid(energy, self.frequency)
        m1 = np.trapezoid(energy*self.frequency, self.frequency)

        hm0 = 4 * np.sqrt(m0)

        # Peak Period
        peak_idx = np.argmax(energy)
        tp= 1.0 / self.frequency[peak_idx]


        self.hm0 = hm0
        self.tp = tp

