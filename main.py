from fastapi import FastAPI, HTTPException
import uvicorn

app = FastAPI()

users = [
    {"id": 1, "name": "Ali", "age": 20, "address": "Tashkent"},
    {"id": 2, "name": "Vali", "age": 22, "address": "Samarkand"},
    {"id": 3, "name": "Hasan", "age": 19, "address": "Bukhara"},
    {"id": 4, "name": "Husan", "age": 25, "address": "Tashkent"},
    {"id": 5, "name": "Olim", "age": 21, "address": "Fergana"},
]

@app.get("/users/")
def get_users():
    return users


@app.get("/users/{user_id}")
def get_user_by_id(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")


@app.get("/users/address/{address}")
def get_user_by_address(address: str):
    result = [user for user in users if user["address"].lower() == address.lower()]

    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    return result


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)