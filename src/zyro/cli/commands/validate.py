from __future__ import annotations
from pathlib import Path
import json
import typer

from zyro.core.config.loader import load_config
from zyro.core.config.validator import validate_config
from zyro.core.exceptions import ConfigLoadError, ConfigValidationError
from zyro.utils.validation import ensure_yaml_exists

def validate(config: Path, strict: bool = True, output: str | None = None) -> None:
    """Validates the config file.""" 
    try:
        ensure_yaml_exists(config)
        raw_cfg = load_config(config)
        result = validate_config(raw_cfg, strict=strict)

        if output is not None and output.lower() == "json":
            typer.echo(json.dumps({"valid": True, "warnings": result.warnings}, indent=2))
        else:
            typer.secho("Config is valid", fg=typer.colors.GREEN, bold=True)
            if result.warnings:
                typer.secho("Warnings:", fg=typer.colors.YELLOW, bold=True)
                for w in result.warnings:
                    typer.secho(f" - {w}", fg=typer.colors.YELLOW)
        raise typer.Exit(code=0)

    except (ConfigLoadError, ConfigValidationError) as e:
        if output is not None and output.lower() == "json":
            typer.echo(json.dumps({"valid": False, "error": str(e), "details": getattr(e, "details", None)}, indent=2))
        else:
            typer.secho("Config validation failed", fg=typer.colors.RED, bold=True)
            typer.echo(str(e))
            details = getattr(e, "details", None)
            if details:
                typer.secho("Details:", fg=typer.colors.RED)
                for d in details:
                    typer.echo(f" - {d}")
        raise typer.Exit(code=1)