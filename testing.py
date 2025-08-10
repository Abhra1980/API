#put and delete
from fastapi import FastAPI
from pydantic import BaseModel

#object of fastapi
app = FastAPI()

user_db = {
    
    1:{'name':'Abhraj', 'age': 30},
    2:{'name':'Abhraj1', 'age': 31},
    3:{'name':'Abhraj2', 'age': 32},
    4:{'name':'Abhraj3', 'age': 33}
    
}

class User(BaseModel):
    name:str
    age:int
    
@app.put('/user_db/data/v1/update/{user_id}')
def user_update(user_id: int, user:User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {'message': 'User updated sucessfully', 'user': user_db[user_id]} 
    else:
        return {'message': 'User not found'}
    
@app.delete("/user_db/data/v1/delete/{user_id}")    
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return {"messge": "User Deeleted sucessflyy"}
    else:
        return {"not able to find user"}
