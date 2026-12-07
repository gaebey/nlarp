import asyncio
import importlib

import bindings


def getpath(name: str) -> str:
    if name in bindings.util: return "utilities." + bindings.util[name]
    elif name in bindings.server: return "server." + bindings.server[name]
    else: return ""

def call(input: str, args):

    if input == "--help":
        print("idk how to set --help up yet...")
    else:
        link = getpath(input)
        if link == "": return print("invalid command: " + input + ".")
        asyncio.run(importlib.import_module(link).run(args))
