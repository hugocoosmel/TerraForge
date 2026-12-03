# Funciones para modelar el terreno
from generation import generar_mapa_alturas
import numpy as np
from matplotlib import pyplot as plt

def redistribute(terrain_map: np.ndarray, power: float = 1, fudge_factor: float = 1) -> np.ndarray:
    """Modela el terreno alzando o tirando de los valles de nuestro mapa

    :param terrain_map: Mapa de alturas.
    :type terrain_map: np.ndarray
    :param power: Exponente al que elevaremos las alturas del mapa. A menor exponente, más alzados los valles.
    :type power: float
    :param fudge_factor: Factor que modeliza el terreno antes de elevarlo al exponente.
    :type fudge_factor: float
    :return: Mapa de alturas redistribuido.
    :rtype: np.ndarray
    """

    return np.pow(terrain_map*fudge_factor, power)

if __name__ == '__main__':
    mapa_alturas = generar_mapa_alturas((512, 512), octavas=4) # Falta añadir un zoom factor en generation
    mapa_alturas_redistribuido = redistribute(mapa_alturas, 1, 0.95)
    plt.imshow(mapa_alturas_redistribuido, cmap="terrain", interpolation="nearest", vmin=0, vmax=1)
    plt.colorbar(label='Elevación')
    plt.show()