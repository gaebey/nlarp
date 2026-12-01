import importlib

from . import bindings


def getpath(name: str) -> str:
    if name in bindings.util: return "utilities." + bindings.util[name]
    else: return ""

def call(input: str, args):

    if input == "--help":
        print("idk how to set --help up yet...")
    else:
        link = getpath(input)
        if link == "": return print("invalid command: " + input + ".")

        importlib.import_module(link).run(args)
