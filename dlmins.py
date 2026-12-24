#!/usr/bin/env python3
"""dlmins: minutes to download a file."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: size_gb, speed_mbps."""
    return round(a*8000/b/60,1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: dlmins.py size_gb speed_mbps")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "minutes")
