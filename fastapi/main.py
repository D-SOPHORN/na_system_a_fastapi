from fastapi import FastAPI

import db

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "DARA SOPHORN", "id": "e20221520"}


@app.post("/")
async def root(name: str, age: int):
    return {"message": f"Hello {name}, you are {age} years old"}


def to_json(users):
    # ObjectId is not JSON, so send _id as text
    return [{**u, "_id": str(u["_id"])} for u in users]


@app.post("/user")
def create_user(name: str, id: str):
    user_id = db.create_user(name, id)
    return to_json(db.read_user(str(user_id)))


@app.get("/user")
def read_users():
    return to_json(db.read_user())


@app.get("/user/{user_id}")
def read_user(user_id: str):
    return to_json(db.read_user(user_id))


@app.put("/user/{user_id}")
def update_user(user_id: str, name: str):
    db.update_user(user_id, name)
    return to_json(db.read_user(user_id))


@app.delete("/user/{user_id}")
def delete_user(user_id: str):
    db.delete_user(user_id)
    return {"deleted": user_id}
