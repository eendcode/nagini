from pydantic_settings import SettingsConfigDict, BaseSettings
from pydantic import BaseModel, Field
from typing import List
from mitmproxy import http

import logging
import json


# class JsonFormatter(logging.Formatter):
#     def format(self, record):
#         log_record = {
#             "level": record.levelname,
#             "time": self.formatTime(record, self.datefmt),
#             "message": record.getMessage(),
#             "name": record.name,
#             "filename": record.filename,
#             "lineno": record.lineno,
#         }
#         return json.dumps(log_record)



class Regex(BaseModel):
    name: str
    value: str

class Content(BaseModel):
    allowed: List[Regex] = []      # default empty list
    forbidden: List[Regex] = []
    flag: List[Regex] = []

class Regexes(BaseModel):
    general: Content
    user_agents: Content = Field(..., alias="user-agents")

class Config(BaseModel):
    regexes: Regexes


class Settings(BaseSettings):
    """
    Load environment variables
    """
    PARAMETER_MAX_LENGTH: int = 15
    LISTEN_PORT: int = 1025
    LISTEN_ADDR: str = "0.0.0.0"


def response_403() -> http.Response: 
    return http.Response.make(
        status_code=403,
        content="i have seen your heart, and it is mine",
        headers={"Content-Type": "text/plain", "server": "nagini/0.2.0"}
    )