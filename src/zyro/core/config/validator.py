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
    
    # Validates through pydantic schema
    try:
        cfg = ZyroConfig(**config_data)
    except ValidationError as e:
        details = [f"{err['loc']}: {err['msg']}" for err in e.errors()]
        raise ConfigValidationError("Schema validation failed", details) from e
    
    seen = set()
    for ep in cfg.endpoints:
        base_path = ep.base_path 
        for route in ep.routes:
            full_path = f"{base_path.rstrip("/")}{route.path}" 
            key = (route.method.upper(), full_path)
            if key in seen:
                warnings.append(f"Duplicate route found: {route.method} {full_path}") 
            else:
                seen.add(key) 
    
    return ValidatorResult(warnings = warnings)