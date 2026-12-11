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
def part1(data, TEST, DEBUG):
    if TEST:
        # identify end of each map
        end_locs = np.where(data == 'NEW')[0]
        if DEBUG:
            print(end_locs)
        start = 0
        for e in end_locs:
        # extract each test map
            tree_map = data[start:e]
            if DEBUG:
                print(tree_map)
            tree_locations = mu.get_tree_locations(tree_map)
            if DEBUG:
                print(f'Tree locations: {tree_locations}')
            start = e + 1

    return 0

def part2(data, TEST, DEBUG):
    return 0

#   Main Function
def main():
    ifile = 'data/DAY03.tstdata'
    data = mu.getdata(ifile)
    print(part1(data, TEST, DEBUG))
    print(part2(data, TEST, DEBUG))

if __name__ == "__main__":
    main()