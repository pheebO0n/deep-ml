import numpy as np

def oddness(value, readings):
    # value: one reading to judge
    # readings: every sensor's reading, value included
    # return how unusual value is (0 = typical)
    middle = np.median(readings)
    gap = np.median(np.abs(np.array(readings) - middle))
    return (value - middle) / gap