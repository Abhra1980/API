from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get('/')
def mult(a,b):
    return a*b

print(mult(9,3))
#uvicorn mult:app --reload