
from fastapi import FastAPI
from app.database import Base, engine
from app.routes import router
from app.exceptions import add_handlers

Base.metadata.create_all(bind=engine)

app = FastAPI()

add_handlers(app)
app.include_router(router)
