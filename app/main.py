from fastapi import FastAPI
from app.routes import hello
from app.routes import auth
from app.database import engine
from app.models.user import User

User.metadata.create_all(bind=engine)


app = FastAPI()

app.include_router(hello.router)
app.include_router(auth.router)
