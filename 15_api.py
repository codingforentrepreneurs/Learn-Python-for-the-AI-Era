# fastapi -> FastAPI
from fastapi import FastAPI


api = FastAPI()


# http://something.com 
# http://something.com/about -> About Page -> HTML -> Python str
# http://localhost/api/service -> API Service Page -> JSON -> Python Dictionary
# http://127.0.0.1:8000/api/service
# http://localhost:8000/api/service

@api.get("/api/service") # -> HTTP METHOD of 'GET'
def read_service():
    return {"hello": "world"}