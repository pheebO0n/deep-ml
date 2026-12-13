def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    dif_square = 0 
    for i in range(len(a)):
        dif_square += (b[i] - a[i])**2

    return dif_square**(1/2)