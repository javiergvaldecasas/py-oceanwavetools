import numpy as np
from analysis.zero_crossing_analysis import ZeroCrossingAnalysis

class SpectrumToTimeSeries:
    def __init__(self, spectrum, duration, dt):
        self.spectrum = spectrum
        self.duration = duration
        self.dt = dt
        self.time = self._make_time()
        self.eta = None

    def _make_time(self):
        """Crea el vector temporal a partir de duración y dt"""
        return np.arange(0, self.duration, self.dt)


    def random_phase_method(self, seed=None):
        """
        Genera serie temporal de oleaje mediante el método de fases aleatorias
        usando operaciones matriciales (sin bucle explícito).
        """
        if seed is not None:
            np.random.seed(seed)

        df = self.spectrum.df   # resolución en frecuencia
        amplitudes = np.sqrt(2 * self.spectrum.sf * df)
        phases = np.random.uniform(0, 2*np.pi, len(self.spectrum.f)) # white noise

        # Creamos malla 2D: time[:, None] es (Nt x 1), freqs[None, :] es (1 x Nf)
        arg = 2*np.pi*self.spectrum.f[None, :]*self.time[:, None] + phases[None, :]
        # (Nt x Nf), luego multiplicamos por amplitudes y sumamos sobre frecuencias
        eta = np.sum(amplitudes[None, :] * np.cos(arg), axis=1)
        self.eta = eta


        return self.time, eta

    def inverse_fft_method(self):
        """Genera serie temporal usando transformada inversa"""
        pass

    def _xor_pos(self, shift_register_size=12,xor_pos=1):

        if shift_register_size==10:
            pass
        elif shift_register_size==11:
            pass
        elif shift_register_size==12:
            pass
        elif shift_register_size==13:
            pass
        elif shift_register_size==14:
            pass
        elif shift_register_size==15:
            pass
        elif shift_register_size==16:
            pass
        else:
            raise ValueError("shift_register_size must be 10, 11, 12, 13, 14, 15 or 16")


    def _create_shift_register_time_series(self, shift_register_size=12,xor_pos=1):



        pass
    def shift_register_method(self, shift_register_size=12):

        pass

