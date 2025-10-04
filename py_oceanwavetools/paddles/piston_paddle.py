import numpy as np
from utils.dispersion_equation import dispersion_equation


class PistonPaddle:

    def __init__(self, depth, freqs, k):

        self.eth = self._get_transfer_function(depth, freqs, k)


    @staticmethod
    def _get_transfer_function(depth, freqs, k):

        s = dispersion_equation(k, depth, freqs)
        N = 0.5 + ((s * depth) / (np.sinh(2 * s * depth)))

        eth = np.tanh(s * depth) / N

        return eth

    def get_piston_position(self, depth):

        pass


