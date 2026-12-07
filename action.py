import asyncio
import importlib
from typing import Any

import bindings
import helper


def getpath(name: str) -> str:
    if name in bindings.util:
        return "utilities." + bindings.util[name]
    elif name in bindings.server:
        return "server." + bindings.server[name]
    else:
        return ""


def get_dependancies(list: list[str]) -> dict[str, (Any)]:
    required = {}
    for dep in list:
        try:
            required[dep] = getattr(helper, dep)
        except AttributeError:
            print(dep + " not in helper mod. exiting...")
            break

    return required


def call(input: str, args):

    if input == "--help":
        print("idk how to set --help up yet...")
    else:
        link = getpath(input)
        if link == "":
            return print("invalid command: " + input + ".")
        # asyncio.run(importlib.import_module(link).run(args))
        mod = importlib.import_module(link)
        try:
            required = getattr(mod, "declares")
            new_dep = get_dependancies(required)
            asyncio.run(mod.run(args, new_dep))
        except AttributeError:
            asyncio.run(mod.run(args))
