from fastapi import FastAPI

app = FastAPI()


#decorator
@app.get("/")
def add(a:int,b:int):
    return a + b

print(add(3,4))

#uvicorn test:app --reload