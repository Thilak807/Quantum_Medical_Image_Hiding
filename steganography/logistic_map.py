# Logistic Map Key Generator
import numpy as np

def logistic_map(h0, delta, size):
    h = np.zeros(size)
    h[0] = h0
    for i in range(1, size):
        h[i] = delta * h[i-1] * (1 - h[i-1])
    return h

def logistic_key_stream(h0, delta, size, max_val=255):
    seq = logistic_map(h0, delta, size)
    # Scale to integer key stream
    return np.mod(np.floor(seq * (max_val+1)), max_val+1).astype(np.uint8)
