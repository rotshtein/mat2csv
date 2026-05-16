import os
from pathlib import Path
from typing import Optional
from importlib.metadata import version, PackageNotFoundError
from scipy.io import loadmat
import numpy as np
import typer

try:
    __version__ = version("mat2csv")
except PackageNotFoundError:
    __version__ = "unknown"

app = typer.Typer()

def version_callback(value: bool):
    if value:
        typer.echo(f"mat2csv version {__version__}")
        raise typer.Exit()

@app.command()
def main(
    mat_file: Path = typer.Option(..., "-m", help="Input .mat file to convert."),
    csv_file: Optional[Path] = typer.Option(None, "-c", help="Output .csv file path. Defaults to the same name as the input with a .csv extension."),
    version: Optional[bool] = typer.Option(None, "--version", callback=version_callback, is_eager=True, help="Show version and exit."),
):
    """Convert a MATLAB .mat file to a CSV file."""
    mat_filename = str(mat_file)

    if not os.path.exists(mat_filename):
        typer.echo(f"Error: The file '{mat_filename}' was not found.", err=True)
        raise typer.Exit(1)

    typer.echo(f"Reading {mat_filename}...")

    mat_contents = loadmat(mat_filename)
    data_keys = [key for key in mat_contents.keys() if not key.startswith('__')]

    if not data_keys:
        typer.echo("Error: No data variables found inside the .mat file.", err=True)
        raise typer.Exit(1)

    target_variable = data_keys[0]
    typer.echo(f"Found variable(s): {data_keys}")
    typer.echo(f"Exporting '{target_variable}'...")

    data_array = mat_contents[target_variable]

    output = str(csv_file) if csv_file else os.path.splitext(mat_filename)[0] + '.csv'

    try:
        np.savetxt(output, data_array, delimiter=',', fmt='%.18e')
        typer.echo(f"Success! Saved as '{output}'")
    except ValueError as e:
        typer.echo(f"\nConversion Error: {e}", err=True)
        typer.echo("Note: CSV files only support 2D grids. Structs, cell arrays, and 3D matrices cannot be directly exported.", err=True)
        raise typer.Exit(1)

def run():
    app()

if __name__ == "__main__":
    app()
