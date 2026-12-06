#    Advent of Code 2026
#    Day 1
#    Written by Selene Schmittling
#
#
#   Import Statements
import numpy as np
import polars as pl
import os
import my_utils as mu

#   Constants
TEST = False

#   Utility Functions
def part1(data):
    # convert to polars dataframe
    df = pl.DataFrame({"data": data})

    # find top 3 most common values and their counts
    top3 = df["data"].value_counts(sort=True).head(3)
    print(top3)

    # calculate produce of top 3 values
    result = top3["data"].product()
    
    return result

def part2(data):
    # convert to polars dataframe
    df = pl.DataFrame({"data": data})

    # find bottom 3 least common values and their counts
    bottom3 = df["data"].value_counts(sort=True).tail(3)
    print(bottom3)

    # calculate product of bottom 3 values
    result = bottom3["data"].product()
    
    return result

#   Main Function
def main():
    if TEST:
        ifile = "data/DAY01.tstdata"
    else:
        ifile = 'data/DAY01.data'
    data = mu.getdata(ifile, pflag=0)
    print(part1(data))
    print(part2(data))

if __name__ == "__main__":
    main()