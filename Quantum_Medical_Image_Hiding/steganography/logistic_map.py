def logistic_map(h,delta,n):
    seq=[]
    for _ in range(n):
        h=delta*h*(1-h)
        seq.append(int(h*255))
    return seq