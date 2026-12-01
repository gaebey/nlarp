#!/usr/bin/env python3

import sys

import utilities.main as util


def main() -> None:
    if len(sys.argv) < 2: # command itself takes an argument slot
        print("please provide an argument.")
    else:
        util.call(sys.argv[1])

main()
