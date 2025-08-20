from __future__ import annotations
from pathlib import Path
from typing import Any, Dict
import yaml
from zyro.core.exceptions import ConfigLoadError

def load_config(file_path: Path) -> Dict[str, Any]:
    try:
        with file_path.open('r', encoding='utf-8') as file:
            config = yaml.safe_load(file)
            if not isinstance(config, dict):
                raise ConfigLoadError(f"Configuration file {file_path} does not contain a valid YAML dictionary.")
            return config
    except yaml.YAMLError as e:
        raise ConfigLoadError(f"Error loading YAML file {file_path}: {e}")
    except FileNotFoundError:
        raise ConfigLoadError(f"Configuration file {file_path} does not exist.")
    except Exception as e:
        raise ConfigLoadError(f"An unexpected error occurred while loading the configuration file {file_path}: {e}") from e