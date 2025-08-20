from __future__ import annotations
from typing import List, Literal, Optional, Dict, Any 
from pydantic import BaseModel, Field, HttpUrl

HTTPMethod = Literal['GET', 'POST', 'PUT', 'DELETE', 'PATCH']

class ResponseSchema(BaseModel):
    type: Literal["string", "json", "object", "array", "number", "boolean"] = "json"
    example: Optional[Any] = None

class RouteSchema(BaseModel):
    path: str = Field(..., description="The path of the route, e.g., '/users/{user_id}'", min_length = 1)
    method: HTTPMethod = "GET" 
    response: ResponseSchema = Field(default_factory = ResponseSchema)

class MiddlewareSchema(BaseModel):
    name: str = Field(..., description="The name of the middleware, e.g., 'auth', 'logging'", min_length = 1)
    config: Dict[str, Any] = Field(default_factory = dict, description="Configuration options for the middleware")

class AuthSchema(BaseModel):
    enabled: bool = False
    provider: Optional[Literal["jwt", "oauth2", "api_key"]] = None
    config: Dict[str, Any] = Field(default_factory = dict, description="Configuration options for the authentication provider")

class ServerSchema(BaseModel):
    host: str = "127.0.0.1"
    port: int = Field(8000, ge=1, le=65535, description = "Port number for the server")
    hot_reload: bool = False 

class ZyroConfig(BaseModel):
    routes: List[RouteSchema] = Field(default_factory = list, description = "List of API routes")
    middlewares: List[MiddlewareSchema] = Field(default_factory = list, description = "List of middleware configurations")
    auth: AuthSchema = Field(default_factory = AuthSchema, description = "Authentication configuration")
    server: ServerSchema = Field(default_factory = ServerSchema, description = "Server configuration")