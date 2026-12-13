def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    n = len(speeds)
    distance = 60 * n 
    t_total = 0
    for i in speeds:
        t_total += 60/i
    
    return distance/t_total
