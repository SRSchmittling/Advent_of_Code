from logging import DEBUG

import numpy as np
import pandas as pd

def getdata(ifile, pflag=0):
    f = open(ifile,"r")
    indata = f.readlines()
    f.close()
    data = []
    for d in indata:
        data.append(d.strip())
        if pflag:
            print(data)
    return np.asarray(data)

def split_test_data(data):
    # splits test data into DAY01 and DAY02 data
    target = "-----"
    idx = np.where(data ==target)[0][0]
    day01_data = data[:idx]
    day02_data = data[idx+1:]
    return day01_data, day02_data
    

# DAY01

def get_distance_1(prev, curr, firstchar, DEBUG):
    waypoints = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5,  "v": 6}
    if firstchar:
        if curr=="r":
            distance = 6
        else:
            distance = waypoints[curr] - 1
            firstchar = False
        if DEBUG:
            print(f"firstchar: {firstchar}, curr: {curr}, distance: {distance}")
    else:
        if waypoints[prev] < waypoints[curr]:
            distance = waypoints[curr] - waypoints[prev]
        else:
            if waypoints[curr] == waypoints[prev]:
                distance = 6
            else:
                distance = waypoints["v"]-waypoints[prev]+waypoints[curr]
#        if DEBUG:
#            print(f"prev: {prev}, curr: {curr}, distance: {distance}")
    prev = curr
    return distance, prev, firstchar

def get_distance(prev, curr, DEBUG):
    waypoints = pd.DataFrame(
        [
            [6, 1, 2, 3, 4, 5],
            [5, 6, 1, 2, 3, 4],
            [4, 5, 6, 1, 2, 3],
            [3, 4, 5, 6, 1, 2],
            [2, 3, 4, 5, 6, 1],
            [1, 2, 3, 4, 5, 6]
        ],
        index=["r", "o", "y", "g", "b", "v"],
        columns=["r", "o", "y", "g", "b", "v"]
    )
    if prev == "":
        distance = waypoints.loc["r", curr]
    else:
        distance = waypoints.loc[prev, curr]
    prev = curr
    return distance, prev

# DAY 02

def sort_waypoints(line):
    order = ['r', 'o', 'y', 'g', 'b', 'v']
    # create rank mapping
    rank = {char: i for i, char in enumerate(order)}
    sorted_s = np.str_("".join(sorted(str(line), key=lambda c: rank.get(c, len(order)))))
    if DEBUG:
        print(sorted_s)
    return sorted_s
