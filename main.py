#!/usr/bin/env python3
"""One line, as a dog complaining about its human."""

import os

LINE = "The new flat robot eats my crumbs off the floor and gets called a good boy for it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
