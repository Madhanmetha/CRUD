from fastapi import FastAPI
from fastapi import Body
from pydantic import BaseModel
from typing import Optional

app=FastAPI()

class Post(BaseModel):
    Name : str
    Age : str
    Eligible : bool = True
    Gender : Optional[int] = None

@app.get("/")
def root():
    return {"hello":" Welcome to my API "}

@app.get("/posts")
def my_posts():
    return {'post':'story'}

@app.post("/createPost")
def Create_post(new_post:Post):
    new_post.model_dump()
    return {"data":new_post}
