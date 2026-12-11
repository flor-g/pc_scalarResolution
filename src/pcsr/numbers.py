"""The numbers a report prints, kept as values: results/numbers.json (refactoring.md §4).

A report records a number beside the line that prints it:

    record("F.3", cls, level, "lam", value=f["lam"])

`collect()` gathers what one report records into a nested dict; the runner writes the dicts of the
reports it ran into results/numbers.json, one key per report, and keeps the entries of the reports it
did not run. Values are stored at full precision (JSON writes a float as its shortest repr, which
reads back to the same double), so a test or a figure rounds them as the text does.

Outside `collect()`, `record` does nothing: a report called on its own prints as before.

Only numbers the model or the data determine are recorded. Wall-clock times are not, so the file
changes only when a result does.
"""

import contextlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NUMBERS = ROOT / "results" / "numbers.json"

_collecting = []


@contextlib.contextmanager
def collect():
    """Gather the numbers recorded inside the block; yields the dict they go into."""
    store = {}
    _collecting.append(store)
    try:
        yield store
    finally:
        _collecting.pop()


def record(*path, value):
    """Store `value` at `path` (strings) in the innermost `collect()`; no-op outside one."""
    if not _collecting:
        return
    if not path or not all(isinstance(p, str) for p in path):
        raise TypeError(f"a path is one or more strings, not {path!r}")
    node = _collecting[-1]
    for key in path[:-1]:
        node = node.setdefault(key, {})
        if not isinstance(node, dict):
            raise KeyError(f"{path!r}: {key!r} already holds a value")
    if path[-1] in node:
        raise KeyError(f"{path!r} recorded twice")
    node[path[-1]] = plain(value)


def plain(value):
    """`value` as JSON types: numpy scalars and arrays to floats, ints and lists; no NaN or inf."""
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if hasattr(value, "tolist"):                       # numpy scalar or array
        return plain(value.tolist())
    if isinstance(value, bool) or value is None or isinstance(value, (int, str)):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError(f"{value!r} has no JSON form; record it as a string or leave it out")
        return value
    raise TypeError(f"cannot record a {type(value).__name__}")


def load(path=NUMBERS):
    """The recorded numbers, {report: {...}}; empty if the file does not exist."""
    path = Path(path)
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def write(updates, order, path=NUMBERS):
    """Replace the entries of the reports in `updates`, keep the others, write in `order`."""
    data = load(path)
    data.update(updates)
    data = {name: value for name, value in data.items() if value}   # a report that records nothing
    ordered = {name: data[name] for name in order if name in data}
    ordered.update({name: value for name, value in data.items() if name not in ordered})
    Path(path).write_text(json.dumps(ordered, indent=1, ensure_ascii=False, allow_nan=False) + "\n",
                          encoding="utf-8")


def lookup(data, path):
    """The value at a path given as 'report/key/key...'."""
    node = data
    for key in path.split("/"):
        node = node[key]
    return node
