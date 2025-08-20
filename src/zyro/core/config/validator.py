from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, List
from pydantic import ValidationError
from zyro.core.config.schema import ZyroConfig
from zyro.core.exceptions import ConfigValidationError 

@dataclass
class ValidatorResult:
    warnings: List[str]

def validate_config(config_data: Dict[str, Any], strict: bool = True) -> ValidatorResult:
    warnings: List[str] = []
    try:
        cfg = ZyroConfig(**config_data)
    except ValidationError as e:
        details = [f"{err['loc']}: {err['msg']}" for err in e.errors()]
        raise ConfigValidationError("Schema validation failed", details) from e
    
    seen = set()
    for route in cfg.routes:
        key = (route.method.upper(), route.path)
        if key in seen:
            warnings.append(f"Duplicate route found: {route.method} {route.path}")
        else:
            seen.add(key)

    if cfg.auth.enabled and not cfg.auth.provider:
        msg = "Authentication is enabled but no provider is specified."
        if strict:
            raise ConfigValidationError(msg)
        warnings.append(msg)
    
    return ValidatorResult(warnings = warnings)