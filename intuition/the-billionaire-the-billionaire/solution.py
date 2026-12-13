def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    salaries = sorted(salaries)
    n = len(salaries)
    if n%2 == 0:
        return ( salaries[n//2] + salaries[n//2-1] )/2
    else:
        return salaries[(n+1)//2-1]