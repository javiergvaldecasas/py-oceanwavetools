import numpy as np


def DigitalFilter(h, w, input_signal, fclock, bits):
    """
    Traducción de la función MATLAB DigitalFilter a Python.

    Parámetros:
    -----------
    H : array_like
        Respuesta en frecuencia.
    w : array_like
        Vector de frecuencias angulares (rad/s).
    WhiteNoise : array_like
        Señal de ruido blanco.
    fclock : float
        Frecuencia de muestreo.
    bits : int
        Número de puntos para el filtro.

    Devuelve:
    ---------
    SerieTemporal : ndarray shape (N, 2)
        Columna 1: tiempo
        Columna 2: señal filtrada 
    """

    # 2. Mirror de H
    h = np.transpose(h)
    h = np.concatenate([np.flip(h), h])

    # 3. Calcular hd(n) por integración numérica
    numpoints = bits
    hd = np.zeros(numpoints, dtype=float)
    dif = w[1] - w[0]

    for k in range(numpoints):
        m = k - (numpoints // 2)
        funcion = np.real(h * np.exp(1j * m * w))

        # integración trapezoidal
        integral = np.trapezoid(funcion, w)
        hd[k] = integral / (2 * np.pi)

    hd2 = np.real(hd)

    # 4. Convolución con la señal de entrada
    output_signal = np.convolve(input_signal, hd2, mode="same")


    N = len(input_signal)
    duration = N / fclock
    t = np.linspace(1 / fclock, duration, N)


    return t, output_signal
