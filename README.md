# palap

palap grew out of a script I kept copying between projects to handle ragged rows in CSV files.

palap: compact csv utility for ragged rows (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)
- [Releases](https://github.com/fehoz/palap/releases)
- [Wiki](https://github.com/fehoz/palap/wiki)

## Install

```sh
pip install git+https://github.com/fehoz/palap
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m palap input.csv
```

Or from code:

```python
from main import run

status = run(["--strict", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--max N` | stop after N rows |
| `--fix` | write a corrected copy next to the input |
| `--report json` | print findings as one JSON object per line |

## Why

The tool exists because header names often differ only in case, spaces or punctuation. A related trap is that RFC 4180 is followed loosely; quoted newlines inside fields are common.

## Edge cases it handles

- Excel adds a BOM and may use semicolons in some locales.
- Numeric-looking IDs lose leading zeros when opened in spreadsheets.
- Mixed line endings appear when files are concatenated.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Header names often differ only in case, spaces or punctuation. RFC 4180 is followed loosely; quoted newlines inside fields are common. Excel adds a BOM and may use semicolons in some locales. Numeric-looking IDs lose leading zeros when opened in spreadsheets. Mixed line endings appear when files are concatenated. Empty trailing columns change the field count per row.

## Example report

```
palap: row 1: warn - header names often differ only in case, spaces or punctuatio
palap: row 2: fix - RFC 4180 is followed loosely; quoted newlines inside fields 
palap: row 3: fix - Excel adds a BOM and may use semicolons in some locales
palap: row 4: fix - numeric-looking IDs lose leading zeros when opened in spread
palap: row 5: ok - mixed line endings appear when files are concatenated
palap: row 6: warn - empty trailing columns change the field count per row
palap: row 7: warn - header names often differ only in case, spaces or punctuatio
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

The parser never guesses silently; it reports ambiguity. Defaults are strict; flags relax them. There is no configuration file, only flags.

## Changelog

- unreleased: initial version.
