#    Advent of Code 2026
#    Day 3
#    Written by Selene Schmittling
#
#
#   Import Statements
import numpy as np
import os
import my_utils as mu

#   Constants
TEST = True
DEBUG = True

#   Utility Functions
def part1(data):
    if TEST:
        # CHANGE THIS CODE TO DEAL WITH FINAL DATA (NO OCCURENCES OF 'NEXT')
        # identify end of each map
        end_locs = np.where(data == 'NEXT')[0]
        if DEBUG:
            print('----------')
            print('NEW RUN')
            print('----------')
            print(f'NEW locs: {end_locs}')
        start = 0
        for e in end_locs:
        # extract each test map one at a time
            tree_map = data[start:e]
            if DEBUG:
                print(tree_map)
            tree_locations = mu.get_tree_locations(tree_map)
            if DEBUG:
                print(f'Tree locations: {tree_locations}')
            #tree_distances = mu.get_distances(tree_locations)
            if DEBUG:
                print(f'Tree Distances: {tree_distances}')
            start = e + 1

    return 0

def part2(data):
    return 0

#   Main Function
def main():
    if TEST:
        ifile = 'data/DAY03.tstdata'
    else:
        ifile = 'data/DAY03.data'
    data = mu.getdata(ifile)
    print(part1(data))
    print(part2(data))

if __name__ == "__main__":
    main()