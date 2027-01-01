import numpy as np
import math

def sigmoid(z):
    a = np.exp(-z)
    b = 1 / (1 + a)

    print(b)
    return b

sigmoid(0.6)