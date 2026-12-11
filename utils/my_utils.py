import numpy as np

def getdata(ifile):
    f = open(ifile,"r")
    indata = f.readlines()
    f.close()
    data = []
    for d in indata:
        data.append(int(d))
    return np.asarray(data)