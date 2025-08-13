from typing import Union

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional as Optinal
from blog.routes import router as blog_router
from user.routes import router as user_router
from auth.routes import router as auth_router
app = FastAPI()

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(blog_router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=9000)
# run :  python main.py uvicorn main:app --reload