from __future__ import annotations
from pathlib import Path 
from zyro.core.exceptions import ConfigLoadError

def ensure_yaml_exists(file_path: Path) -> None:
    if not file_path.exists():
        raise ConfigLoadError(f"Configuration file {file_path} does not exist.")
    if file_path.suffix.lower() not in {'.yaml', '.yml'}:
        raise ConfigLoadError(f"Configuration file {file_path} is not a YAML file.")