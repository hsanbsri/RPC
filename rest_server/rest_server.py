from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class AddRequest(BaseModel):
    a: int
    b: int

@app.post("/add")
def add_numbers(req: AddRequest):
    return {"result": req.a + req.b}
