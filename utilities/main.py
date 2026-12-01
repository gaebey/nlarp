import importlib

from . import bindings


def getpath(name: str) -> str:
    if bindings.util[name]: return "utilities." + bindings.util[name]
    return ""

def call(input: str):

    if input == "--help":
        print("idk how to set --help up yet...")
    else:
        importlib.import_module(getpath(input)).run()
