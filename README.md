# mat2csv

Convert MATLAB `.mat` files to CSV.

## Installation

```bash
pip install mat2csv
```

Or with [uv](https://github.com/astral-sh/uv):

```bash
uv tool install mat2csv
```

## Usage

```bash
mat2csv -m input.mat
```

By default, the output CSV is saved next to the input file with the same name. Use `-c` to specify a custom output path:

```bash
mat2csv -m input.mat -c output.csv
```

### Options

| Flag | Description |
|------|-------------|
| `-m` | Input `.mat` file (required) |
| `-c` | Output `.csv` file (defaults to input filename with `.csv` extension) |
| `--version` | Show version and exit |

## Notes

- Exports the first non-metadata variable found in the `.mat` file.
- Only 2D arrays are supported. Structs, cell arrays, and 3D matrices cannot be exported to CSV.
- Requires Python 3.12+.
