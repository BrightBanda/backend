from fastapi import APIRouter

router = APIRouter(prefix="/hello")


@router.get("/")
def say_hello():
    return {"message": "Hello from the new World"}
