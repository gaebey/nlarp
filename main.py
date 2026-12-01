#!/usr/bin/env python3

import sys

import utilities.main as util


def main() -> None:
    if len(sys.argv) < 2: # command itself takes an argument slot
        print("please provide an argument.")
    else:
        new_args = sys.argv.copy()

        # strip to args only
        i = 0
        while i < 2:
            new_args.remove(new_args[0])
            i+=1

        # print(new_args)

        util.call(sys.argv[1], new_args) # first arg is the path for some reason

main()
