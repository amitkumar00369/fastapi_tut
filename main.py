from fastapi import FastAPI
from db.connection import Base,engine
import uvicorn
# from .routes.userRoutes import router 
from src.routes.userRoutes import router


Base.metadata.create_all(bind=engine)


app = FastAPI()
# app.include_router("/user", router)
app.include_router(router, prefix="/api/v1/user")
# app.include_router(admin.router, prefix="/api/v1")


if __name__ == "__main__":

    uvicorn.run(app, host="localhost", port=8000)
    