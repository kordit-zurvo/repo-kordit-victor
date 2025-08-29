"""
Importacion de modulos
Importacion completa
"""

import time
local = time.localtime()
print(local)

resultado = time.asctime()
print(resultado)

import collections
numeros = [1, 1, 2, 1, 2, 1, 4, 5, 3, 3, 21]
contador = collections.Counter(numeros)
print(contador)

import calendar as c
print(c.month(2023, 10))

"""
Importacion parcial
"""
from math import pi, e
print(pi)
print(e)
print(12 + pi + e)

from math import *
print(cos(pi))
print(sin(pi))
