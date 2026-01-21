# uv run fastapi dev 16_api_with_keys.py
from fastapi import FastAPI, Header


api = FastAPI()

@api.get("/api/service")
def read_service(api_key: str = Header(default=None)):
    return {"hello": "world", "api_key": api_key}