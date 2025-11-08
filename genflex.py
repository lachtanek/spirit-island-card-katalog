#!/usr/bin/env python3

def p(s, indent):
    print("{}{}".format(" " * indent, s))

def pflex(i, indent, prefix=None):
    if prefix is None:
        prefix = ""
    else:
        prefix += "-"
    p(".{}flex-{} {{".format(prefix, i), indent)
    p("flex-basis: {}%;".format(i), indent + 4)
    p("}", indent)

def pflexes(indent, prefix=None):
    for i in range(101):
        pflex(i, indent, prefix)

for i in range(101):
    pflex(i, 0)
