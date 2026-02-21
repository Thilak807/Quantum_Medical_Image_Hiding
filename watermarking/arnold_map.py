# Arnold Cat Map (Scrambling)
import numpy as np

def arnold_map(img, iterations=1):
    N = img.shape[0]
    scrambled = np.copy(img)
    for _ in range(iterations):
        temp = np.zeros_like(scrambled)
        for x in range(N):
            for y in range(N):
                x_new = (x + y) % N
                y_new = (x + 2*y) % N
                temp[x_new, y_new] = scrambled[x, y]
        scrambled = temp
    return scrambled

def arnold_inverse(scrambled, iterations=1):
    N = scrambled.shape[0]
    descrambled = np.copy(scrambled)
    for _ in range(iterations):
        temp = np.zeros_like(descrambled)
        for x in range(N):
            for y in range(N):
                x_new = (2*x - y) % N
                y_new = (-x + y) % N
                temp[x_new, y_new] = descrambled[x, y]
        descrambled = temp
    return descrambled
