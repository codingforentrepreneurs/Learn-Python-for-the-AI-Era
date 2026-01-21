# uv run fastapi dev 16_api_with_keys.py
# NAME=abc uv run fastapi dev 16_api_with_keys.py
from dotenv import load_dotenv
import os
from fastapi import FastAPI, Header, HTTPException

load_dotenv()

# print("NAME", os.environ.get("NAME"))
# print("NAME", os.environ.get("NAME"))
# API_KEY="abc123"
VALID_API_KEY = os.environ.get('API_KEY')

api = FastAPI()

@api.get("/api/service")
def read_service(api_key: str = Header(default=None)):
    if VALID_API_KEY != api_key:
        raise HTTPException(status_code=401, detail="Invalid api key")
    return {"hello": "world"}