import os
import sys
import urllib.request
from collections import defaultdict
from datetime import date
from pathlib import Path
from tools import V

_here = Path(sys.argv[0]).resolve()
_dirs = [_here, *_here.parents]


class Grid:
    def __init__(self, s):
        rows = s.split('\n')
        self.grid = defaultdict(lambda: None)
        for j in range(len(rows)):
            for i in range(len(rows[0])):
                self.grid[V(i, j)] = rows[j][i]
        self.width = len(rows[0])
        self.height = len(rows)

    def __repr__(self):
        return str({
            "grid": self.grid.__repr__(),
            "width": self.width,
            "height": self.height,
            })

    def find_sets(self, char):
        s = set()
        for k, v in self.grid.items():
            if v == char:
                s.add(k)
        return s
                

def _load_env():
    for d in _dirs:
        env = d / '.env'
        if env.is_file():
            for line in env.read_text().splitlines():
                key, sep, value = line.partition('=')
                if sep and not key.lstrip().startswith('#'):
                    os.environ.setdefault(key.strip(), value.strip().strip('\'"'))
            return


def _year():
    for d in _dirs:
        if len(d.name) == 4 and d.name.isdigit():
            return int(d.name)
    return date.today().year


def get_input(day, year=None):
    """
    Fetches the input for the given day, by default for the year folder the running script is in.
    Requires AOC_SESSION_COOKIE, set in the environment or in a .env file in or above that folder.
    """
    _load_env()
    session_cookie = os.environ.get('AOC_SESSION_COOKIE')
    if not session_cookie:
        raise ValueError("Session cookie not found. Please set the AOC_SESSION_COOKIE environment variable.")

    url = f'https://adventofcode.com/{year or _year()}/day/{day}/input'
    request = urllib.request.Request(url, headers={'Cookie': f'session={session_cookie}'})
    with urllib.request.urlopen(request) as response:
        return response.read().decode().rstrip()
