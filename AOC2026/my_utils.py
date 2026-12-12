from logging import DEBUG
from collections import Counter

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

def split_day_data(data): 
    # splits test data into PART 1 and PART 2 data (!!!)
    target = "-----"
    idx = np.where(data ==target)[0][0]
    day01_data = data[:idx] # part01
    day02_data = data[idx+1:] # part02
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

def find_max_distance(line, DEBUG):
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
    # count instances of each character in line
    counts = Counter(line)
    # extract list of unique characters in line
    unique_chars = list(set(line))
    if DEBUG:
        print(f"Counts: {counts}")
        print(f"Unique Characters: {unique_chars}")
    prev = 'r'
    max_distance = 0
    while unique_chars:
        # find curr waypoint with max distance from prev
        curr = waypoints.loc[prev,unique_chars].idxmax()
        # get distance from prev to curr; add to max_distance
        dist_from_prev = waypoints.loc[prev,curr]
        max_distance += dist_from_prev
        # get distance associated with copies of curr; add to max_distance
        curr_count = counts[curr]-1
        curr_dist = curr_count * 6 # distance between same waypoints is 6
        max_distance += curr_dist
        # remove curr from unique_chars
        unique_chars.remove(curr)
        if DEBUG:
            print(f"Prev: {prev}, Curr: {curr}, Count: {curr_count}, Curr Distance: {curr_dist}, Max Distance: {max_distance}, Unique Chars: {unique_chars}")
        prev = curr


    # rybryb
    # r -> rrbbyy r->r (6) + r->r (6) + r->b (4) + b->b (6) + b->y (4) + y->y (6) = 32 prev->curr + 6*count-1 + prev->curr + 6*count-1 + prev->curr + 6*count-1

    #You need to find the first character that has the max distance from 'r'.
    #find out how many of those characters you have in counts.
    #generate that many instance of those characters and add it to a new string
    # REVIEW THE MATH PART FOR THIS: WHAT ARE YOU COUNTING?
    # find the max distance between this character and the other characters
    # in unique list

    if DEBUG:
        print(unique_chars)
    return max_distance

# DAY03

def get_tree_locations(tree_map):
    # This function has been passed one tree map
    map_id = 0
    processed_rows = []
    loc_list = []
    for row, map in enumerate(tree_map):
        # In test file each row is a new map, final data should be one row.
        if DEBUG:
            print(f'Row: {row}')
            print(f'Map: {map}')
        tree_locs = [i for i, char in enumerate(map) if char == "#"]
        if DEBUG:
            print(f'Tree locs: {tree_locs}')
        curr_row = np.column_stack((np.full_like(tree_locs, row), tree_locs))
        if DEBUG:
            print(f'Current row coords: {curr_row}')
        #processed_rows.append(curr_row)
        processed_rows.extend(curr_row.tolist())
    return processed_rows

def get_distances(tree_locs):
    import numpy as np
    return 0
