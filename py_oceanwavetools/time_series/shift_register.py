"""
Módulo para generar secuencias pseudoaleatorias usando registros de desplazamiento.
Basado en la función MATLAB ShiftRegister_Light.
"""

import numpy as np


def shift_register_light(seed, bits, n, generator=1):
    """
    Genera una secuencia pseudoaleatoria usando un registro de desplazamiento lineal con retroalimentación (LFSR).

    Args:
        seed (str o array-like): Semilla inicial para el registro. Puede ser un string de bits
                                o una lista/array de valores binarios.
        bits (int): Número de bits esperado en la semilla.
        n (int): Tamaño del registro de desplazamiento (10-28 bits soportados).
        generator (int, optional): Índice del polinomio generador a usar (por defecto 1).
                                  Algunos tamaños tienen múltiples opciones.

    Returns:
        numpy.ndarray: Array con la secuencia pseudoaleatoria generada de longitud 2^n - 1.
                      Los valores están en el rango {-1, 1}.

    Raises:
        ValueError: Si el valor n no está soportado.
        IndexError: Si el índice del generador está fuera del rango válido.

    Example:
        >>> # Generar secuencia con registro de 12 bits
        >>> secuencia = shift_register_light("110101010101", 12, 12)
        >>> print(len(secuencia))
        4095

        >>> # Usar con array de bits
        >>> seed_array = [1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
        >>> secuencia = shift_register_light(seed_array, 12, 12)
    """

    # Definir posiciones XOR según n (polinomios primitivos para LFSR)
    xor_positions = {
        10: [[10, 3]],
        11: [[11, 2]],
        12: [[12, 6, 4, 1]],
        13: [
            [13, 12, 11, 8],
            [13, 4, 3, 1],
            [13, 12, 11, 2],
            [13, 12, 11, 1],
            [13, 12, 10, 9],
            [13, 12, 10, 6],
            [13, 12, 10, 3],
            [13, 12, 9, 7],
            [13, 12, 9, 3],
            [13, 12, 8, 2],
            [13, 12, 7, 6],
            [13, 12, 7, 5],
            [13, 12, 7, 4]
        ],
        14: [
            [14, 13, 12, 2],
            [14, 13, 11, 9],
            [14, 13, 11, 4],
            [14, 13, 10, 8],
            [14, 13, 10, 6],
            [14, 13, 10, 3],
            [14, 13, 8, 6],
            [14, 13, 8, 4],
            [14, 13, 8, 3],
            [14, 13, 7, 3],
            [14, 13, 4, 2],
            [14, 13, 3, 2]
        ],
        15: [
            [15, 14, 13, 11],
            [15, 14, 13, 8],
            [15, 14, 13, 1],
            [15, 14, 12, 3],
            [15, 14, 12, 2],
            [15, 14, 11, 8],
            [15, 14, 11, 6],
            [15, 14, 11, 1],
            [15, 14, 10, 5],
            [15, 14, 10, 2],
            [15, 14, 9, 8],
            [15, 14, 9, 3],
            [15, 14, 9, 2]
        ],
        16: [[16, 14, 13, 11]],
        17: [[17, 14]],
        18: [[18, 11]],
        19: [[19, 18, 17, 14]],
        20: [[20, 17]],
        21: [[21, 19]],
        22: [[22, 21]],
        23: [[23, 18]],
        24: [[24, 23, 22, 17]],
        25: [[25, 22]],
        26: [[26, 6, 2, 1]],
        27: [[27, 5, 2, 1]],
        28: [[28, 25]]
    }

    # Verificar si n está soportado
    if n not in xor_positions:
        raise ValueError(f"Valor n={n} no está soportado. Valores válidos: {list(xor_positions.keys())}")

    # Verificar si el generador está en rango válido
    available_generators = xor_positions[n]
    if generator < 1 or generator > len(available_generators):
        raise IndexError(f"Generador {generator} fuera de rango. Generadores disponibles para n={n}: 1-{len(available_generators)}")

    # Seleccionar las posiciones XOR según el generador (ajustar índice de 1 a 0)
    current_xor_pos = available_generators[generator - 1]

    # Verificar si el número de bits coincide con la longitud de la semilla
    seed_length = len(seed) if hasattr(seed, '__len__') else len(str(seed))
    if seed_length != bits:
        print(f'Warning: El número de bits ({bits}) no coincide con la longitud de la semilla ({seed_length})')

    # Los shift registers crean 2^n-1 números diferentes (secuencia de período máximo)
    ndata = (2**n) - 1

    # Inicializar la variable de salida
    out = np.zeros(ndata, dtype=int)

    # Procesar la semilla
    if isinstance(seed, str):
        # Si la semilla es string, convertir cada carácter a número
        aux = np.array([int(digit) for digit in seed], dtype=int)
    else:
        # Si es lista o array, convertir a numpy array y tomar los primeros n elementos
        aux = np.array(seed[:n], dtype=int)

    # Asegurar que tenemos exactamente n bits
    if len(aux) < n:
        # Rellenar con ceros si es necesario
        aux = np.pad(aux, (n - len(aux), 0), mode='constant')
    elif len(aux) > n:
        # Truncar si es muy largo
        aux = aux[:n]

    # Bucle principal para generar la secuencia
    for k in range(ndata):
        # Calcular XOR de las posiciones especificadas (ajustar índices de 1-based a 0-based)
        out[k] = aux[current_xor_pos[0] - 1]

        # XOR con las demás posiciones
        for pos in current_xor_pos[1:]:
            out[k] ^= aux[pos - 1]

        # Desplazar el registro hacia la derecha
        aux[1:] = aux[:-1]
        # El nuevo bit va al principio
        aux[0] = out[k]

    # Convertir de {0,1} a {-1,1} para compatibilidad con aplicaciones de señales
    out = 2 * out - 1

    return out


def generate_shift_register_phases(n, generator=1, seed=None):
    """
    Genera fases pseudoaleatorias usando un registro de desplazamiento para síntesis de señales.

    Args:
        n (int): Tamaño del registro de desplazamiento.
        generator (int, optional): Índice del polinomio generador (por defecto 1).
        seed (str o array-like, optional): Semilla personalizada. Si None, usa una semilla por defecto.

    Returns:
        numpy.ndarray: Array con fases en radianes (0 a 2π).
    """
    if seed is None:
        # Semilla por defecto: todos unos
        seed = [1] * n

    # Generar secuencia binaria
    binary_sequence = shift_register_light(seed, n, n, generator)

    # Convertir a fases: mapear {-1,1} a {0, π} y luego expandir a {0, 2π}
    phases = np.where(binary_sequence == 1, 0, np.pi)

    return phases


if __name__ == "__main__":
    # Ejemplos de uso
    print("=== Ejemplo de uso de shift_register_light ===")

    # Ejemplo 1: Registro de 12 bits
    print("\n1. Registro de 12 bits:")
    seed_12 = "110101010101"
    sequence_12 = shift_register_light(seed_12, 12, 12)
    print(f"Longitud de la secuencia: {len(sequence_12)}")
    print(f"Primeros 20 valores: {sequence_12[:20]}")
    print(f"Valores únicos: {np.unique(sequence_12)}")

    # Ejemplo 2: Registro de 10 bits con array
    print("\n2. Registro de 10 bits con array:")
    seed_array = [1, 0, 1, 1, 0, 1, 0, 1, 1, 0]
    sequence_10 = shift_register_light(seed_array, 10, 10)
    print(f"Longitud de la secuencia: {len(sequence_10)}")
    print(f"Primeros 15 valores: {sequence_10[:15]}")

    # Ejemplo 3: Múltiples generadores para n=13
    print("\n3. Diferentes generadores para n=13:")
    seed_13 = [1] * 13
    for gen in [1, 2, 3]:
        seq = shift_register_light(seed_13, 13, 13, generator=gen)
        print(f"Generador {gen} - Primeros 10 valores: {seq[:10]}")

    # Ejemplo 4: Generar fases
    print("\n4. Generar fases pseudoaleatorias:")
    phases = generate_shift_register_phases(12)
    print(f"Primeras 10 fases (radianes): {phases[:10]}")
    print(f"Primeras 10 fases (grados): {np.degrees(phases[:10])}")