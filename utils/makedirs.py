#!/usr/bin/env python3
#   makedirs.py
#   Python script to create directory, data subdirectory, data files and python files
#   for 25 days of Advent of Code
#   Arguments: (1) 4-digit Year in format YYYY
#   Creates "AOC<9999>" directory where <9999> = the year passed as argument
#   Creates "AOC<9999>/data/" directory
#   Creates 25 "DAY<99>.data" files in data directory where <99> is a # from 1-25 
#   Creates 25 "DAY<99>.py" files in the "AOC<9999>" directory where <99> is a # from 1-25
#
#

import argparse
import sys
import os
from pathlib import Path

def makeDir(
        dirpath: str
):
    os.mkdir(dirpath)

    # make data directory and data files 1-25
    datadir = os.path.join(dirpath,'data/')
    os.mkdir(datadir)

    for i in range(1,26):
        datafile = datadir + 'DAY' + f'{i:02}' + '.data'
        f = open(datafile, 'w')
        f.close()

    # make code files 1-25
    for i in range(1,26):
        codefile = dirpath + '/' + 'DAY' + f'{i:02}' + '.py'
        templatefile = 'utils/code_template.py'
        with open(codefile,'w') as f, open(templatefile,'r') as t:
            f.write('#    Advent of Code ' + str(year) + '\n')
            f.write('#    Day ' + str(i) + '\n')
            f.write('#    Written by Selene Schmittling\n')
            f.write('#\n')
            f.write('#\n')
            for line in t:
                f.write(line)
        f.close()
        t.close()

    # copy utils file to new directory
    src = Path("utils/my_utils.py")
    dst_dir = Path(dirpath)

    # Copies the file into dst_dir keeping the same name
    src.copy_into(dst_dir)

    
    

def main():
    # Setup the command line parser
    parser = argparse.ArgumentParser(description="Process some inputs.")
    
    # Define an required argument
    parser.add_argument("year", type=str, help="The year of the Advent of Code competion you are doing.")
    
    # Parse inputs
    args = parser.parse_args()
    print(f"Directory and files will be created for Advent of Code {args.year}!")

    print(sys.argv)
if len(sys.argv) == 1:
    sys.exit('Please provide year.')
elif len(sys.argv) > 2:
    sys.exit('Too many arguments. Please only pass year.')
else:
    year = int(sys.argv[1])
    # make directory
    dirpath = 'AOC' + str(year)
    makeDir(dirpath)


if __name__ == "__main__":
    main()








