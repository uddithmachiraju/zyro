from __future__ import annotations
from pathlib import Path
import typer
import sys
import os
from zyro.cli.commands.validate import validate as validate_impl

test_app = typer.Typer(
    name="zyro",
    help="Zyro CLI tool with subcommands",
    no_args_is_help=True,
    add_completion=False
)

@test_app.command("validate")
def validate_cmd(
    config: Path = typer.Option(
        ...,
        "--config", "-c",
        exists=True, dir_okay=False, readable=True,
        help="Path to config file",
    ),
    strict: bool = typer.Option(True, "--strict/--no-strict", help="Enable strict validation"),
    output: str | None = typer.Option(None, "--output", "-o", help="Output format (json)"),
) -> None:
    """Validate a configuration file."""
    validate_impl(config=config, strict=strict, output=output)

@test_app.command("dummy")
def dummy_cmd() -> None:
    """A dummy command to test multiple subcommands."""
    print("Dummy command executed!")

def main():
    test_app()

if __name__ == "__main__":
    main()