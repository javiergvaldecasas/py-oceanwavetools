import numpy as np

class ZeroCrossingAnalysis:
    def __init__(self, time, eta, direction='up'):
        self.time = time
        self.eta = eta
        self.heights=None
        self.periods=None
        self.results=None

        self.zero_upcrossing_analysis()
        self.get_stats()


    def zero_upcrossing_analysis(self, return_individual=False):
        """
        Análisis de oleaje por el método de zero-upcrossing.

        eta: serie temporal de elevación del oleaje
        return_individual: si True devuelve también alturas y periodos individuales

        Returns:
            results: dict con Hs, Tz, N_olas
            (opcionalmente heights, periods)
        """
        t = self.time
        eta = self.eta
        # Detectar cruces por cero ascendentes
        crossings = np.where((eta[:-1] < 0) & (eta[1:] >= 0))[0]

        heights = []
        periods = []

        for i in range(len(crossings) - 1):
            i1, i2 = crossings[i], crossings[i + 1]
            segment = eta[i1:i2 + 1]
            crest = np.max(segment)
            trough = np.min(segment)
            heights.append(crest - trough)
            periods.append(t[i2] - t[i1])

        heights = np.array(heights)
        periods = np.array(periods)

        self.heights=heights
        self.periods=periods



        return heights, periods

    def get_stats(self):

        heights = self.heights
        periods = self.periods

        # Altura significativa (Hs = media del tercio más alto)
        if len(heights) > 0:
            sorted_heights = np.sort(heights)[::-1]
            N = max(1, len(sorted_heights) // 3)
            Hs = np.mean(sorted_heights[:N])
            Tz = np.mean(periods)
        else:
            Hs, Tz = np.nan, np.nan

        results = {
            "Hs": Hs,
            "Hmax": np.max(heights),
            "Hmin": np.min(heights),
            "Hmean": np.mean(heights),
            "Hstd": np.std(heights),
            "Tz": Tz,
            "Tmax": np.max(periods),
            "Tmin": np.min(periods),
            "Tmean": np.mean(periods),
            "Tstd": np.std(periods),
            "N_waves": len(heights)
        }
        self.results = results

        return results
