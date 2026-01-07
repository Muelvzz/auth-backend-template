from fastapi import FastAPI
from app.core.database import engine, Base
from app.routes import users
from app.routes import demo

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title='FastAPI Authentication Demo',
    description='This is just a way for me to know if I had really understood it',
    version='1.0'
)

app.include_router(users.router)
app.include_router(demo.router)