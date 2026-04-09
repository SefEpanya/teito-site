from schemas.user import User
from fastapi import APIRouter
from models.user import users, engine

user_router = APIRouter()

# On enlève "/users" ici puisqu'il est déjà dans le préfixe de index.py
@user_router.get("", tags=["USERS"])
async def get_users():
    with engine.connect() as conn:
        result = conn.execute(users.select()).fetchall()
        return [dict(row._mapping) for row in result]

@user_router.get("/{id}", tags=["USERS"])
async def get_user(id: int):
    with engine.connect() as conn:
        result = conn.execute(users.select().where(users.c.id == id)).fetchall()
        return [dict(row._mapping) for row in result]

@user_router.post("", tags=["USERS"])
async def create_user(user: User):
    with engine.connect() as conn:
        conn.execute(users.insert().values(
            name=user.name,
            email=user.email,
            password=user.password
        ))
        conn.commit() 
        result = conn.execute(users.select()).fetchall()
        return [dict(row._mapping) for row in result]

@user_router.put("/{id}", tags=["USERS"])
async def update_user(id: int, user: User):
    with engine.connect() as conn:
        conn.execute(users.update().where(users.c.id == id).values(
            name=user.name,
            email=user.email,
            password=user.password
        ))
        conn.commit() 
        result = conn.execute(users.select()).fetchall()
        return [dict(row._mapping) for row in result]

@user_router.delete("/{id}", tags=["USERS"])
async def delete_user(id: int):
    with engine.connect() as conn:
        conn.execute(users.delete().where(users.c.id == id))
        conn.commit() 
        result = conn.execute(users.select()).fetchall()
        return [dict(row._mapping) for row in result]