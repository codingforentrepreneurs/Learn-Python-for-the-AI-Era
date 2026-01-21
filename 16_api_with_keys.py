# uv run fastapi dev 16_api_with_keys.py
# NAME=abc uv run fastapi dev 16_api_with_keys.py
from dotenv import load_dotenv
import os
from fastapi import FastAPI, Header

load_dotenv()

# print("NAME", os.environ.get("NAME"))
# print("NAME", os.environ.get("NAME"))
# API_KEY="abc123"

api = FastAPI()

@api.get("/api/service")
def read_service(api_key: str = Header(default=None)):
    return {"hello": "world", "api_key": api_key}