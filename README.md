# dlmins

Clock page CLK2612241930A, published 2026-12-24 19:30 UTC.

dlmins is one small Python file that works out the minutes to download a file. It needs Python 3 and nothing else.

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Quick start

```sh
python3 dlmins.py 8 100
```

Output:

```
10.7 minutes
```

The arguments, in order, are size_gb, speed_mbps. All of them are plain numbers.

## Import it

```python
>>> from dlmins import calc
>>> calc(8, 100)
'10.7'
```

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 dlmins.py 1 10
13.3 minutes
$ python3 dlmins.py 1 50
2.7 minutes
$ python3 dlmins.py 1 100
1.3 minutes
$ python3 dlmins.py 1 300
0.4 minutes
$ python3 dlmins.py 1 1000
0.1 minutes
$ python3 dlmins.py 4 10
53.3 minutes
$ python3 dlmins.py 4 50
10.7 minutes
$ python3 dlmins.py 4 100
5.3 minutes
$ python3 dlmins.py 4 300
1.8 minutes
$ python3 dlmins.py 4 1000
0.5 minutes
$ python3 dlmins.py 8 10
106.7 minutes
$ python3 dlmins.py 8 50
21.3 minutes
$ python3 dlmins.py 8 100
10.7 minutes
$ python3 dlmins.py 8 300
3.6 minutes
$ python3 dlmins.py 8 1000
1.1 minutes
$ python3 dlmins.py 25 10
333.3 minutes
$ python3 dlmins.py 25 50
66.7 minutes
$ python3 dlmins.py 25 100
33.3 minutes
$ python3 dlmins.py 25 300
11.1 minutes
$ python3 dlmins.py 25 1000
3.3 minutes
$ python3 dlmins.py 50 10
666.7 minutes
$ python3 dlmins.py 50 50
133.3 minutes
$ python3 dlmins.py 50 100
66.7 minutes
$ python3 dlmins.py 50 300
22.2 minutes
$ python3 dlmins.py 50 1000
6.7 minutes
$ python3 dlmins.py 100 10
1333.3 minutes
$ python3 dlmins.py 100 50
266.7 minutes
$ python3 dlmins.py 100 100
133.3 minutes
$ python3 dlmins.py 100 300
44.4 minutes
$ python3 dlmins.py 100 1000
13.3 minutes
```

## Code

```python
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
```
## Notes

A gigabyte is taken as a thousand megabytes. Real transfers are slower because of protocol overhead and busy servers.

## Examples

Every row below was printed by the script itself.

| size_gb | speed_mbps | result |
|---|---|---|
| 1 | 10 | 13.3 minutes |
| 1 | 50 | 2.7 minutes |
| 1 | 100 | 1.3 minutes |
| 1 | 300 | 0.4 minutes |
| 1 | 1000 | 0.1 minutes |
| 4 | 10 | 53.3 minutes |
| 4 | 50 | 10.7 minutes |
| 4 | 100 | 5.3 minutes |
| 4 | 300 | 1.8 minutes |
| 4 | 1000 | 0.5 minutes |
| 8 | 10 | 106.7 minutes |
| 8 | 50 | 21.3 minutes |
| 8 | 100 | 10.7 minutes |
| 8 | 300 | 3.6 minutes |
| 8 | 1000 | 1.1 minutes |
| 25 | 10 | 333.3 minutes |
| 25 | 50 | 66.7 minutes |
| 25 | 100 | 33.3 minutes |
| 25 | 300 | 11.1 minutes |
| 25 | 1000 | 3.3 minutes |
| 50 | 10 | 666.7 minutes |
| 50 | 50 | 133.3 minutes |
| 50 | 100 | 66.7 minutes |
| 50 | 300 | 22.2 minutes |
| 50 | 1000 | 6.7 minutes |
| 100 | 10 | 1333.3 minutes |
| 100 | 50 | 266.7 minutes |
| 100 | 100 | 133.3 minutes |
| 100 | 300 | 44.4 minutes |
| 100 | 1000 | 13.3 minutes |

