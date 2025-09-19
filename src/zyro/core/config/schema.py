from __future__ import annotations
from typing import List, Literal, Optional, Dict, Any 
from pydantic import BaseModel, Field, HttpUrl

HTTPMethod = Literal['GET', 'POST', 'PUT', 'DELETE', 'PATCH']

class ResponseSchema(BaseModel):
    model: Optional[str] = None 

class RouteSchema(BaseModel):
    path: str = Field(..., description="The path of the route, e.g., '/'", min_length = 1)
    method: HTTPMethod = "GET" 
    handler: str = Field(..., description="The python path to the handler function")
    description: Optional[str] = None 
    query_model: Optional[str] = None
    response: Dict[int, ResponseSchema] = Field(default_factory=dict) 

class EndpointSchema(BaseModel):
    group: Optional[str] = None 
    version: Optional[str] = "v1" 
    base_path: Optional[str] = "/"
    routes: List[RouteSchema] = Field(default_factory=list) 

class ServerSchema(BaseModel):
    host: str = "127.0.0.1"
    port: int = Field(8000, ge=1, le=65535, description = "Port number for the server")
    hot_reload: bool = False 
    log_level: Optional[Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]] = "INFO" 

class ZyroConfig(BaseModel):
    server: ServerSchema = Field(default_factory = ServerSchema, description = "Server configuration")
    endpoints: List[EndpointSchema] = Field(default_factory=list, description="Grouped API endpoints")