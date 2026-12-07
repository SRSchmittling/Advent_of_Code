#    Advent of Code 2026
#    Day 2
#    Written by Selene Schmittling
#
#
#   Import Statements
from logging import DEBUG

import numpy as np
import os
import my_utils as mu

#   Constants
TEST = False
DEBUG = False


#   Utility Functions
def part1(data):
    total_distance = 0
    for line in data:
        if TEST:
            print("------------")
            print("DAY 1 - NEW LINE")
            print("------------")
        #firstchar = True
        prev = ""
        route_distance = 0
        for curr in line:
            distance, prev = mu.get_distance(prev, curr, DEBUG)
            route_distance += distance
            if DEBUG:
                print(f"Distance from {prev} to {curr}: {distance}")
                print(f"Current Route distance: {route_distance}")
        if DEBUG:
            print(f"Final Route distance: {route_distance}")
        total_distance += route_distance
    if DEBUG:
        print(f"Total distance: {total_distance}")

    return total_distance

def part2(data):
    # get past test data for part 1
    for line in data:
        if TEST:
            print("------------")
            print("DAY 2 - NEW LINE")
            print("------------")
        total_distance = mu.find_max_distance(line, DEBUG)
        if DEBUG or TEST:
            print(f"Total distance: {total_distance}")
    return total_distance

#   Main Function
def main():
    if TEST:
        ifile = "data/DAY02.tstdata"
    else:
        ifile = 'data/DAY02.data'

    if DEBUG:
        print(f"ifile: {ifile}")
    data = mu.getdata(ifile)
    if TEST:
        day01_data, day02_data = mu.split_test_data(data)
    else:
        day01_data = data
        day02_data = data

    if TEST:
        print(day01_data)
        print(day02_data)

    print(f"Answer to Part 1: {part1(day01_data)}")
    # Answer: 3604
    print(f"Answer to Part 2: {part2(day02_data)}")

if __name__ == "__main__":
    main()