from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.models import Base, engine, get_db
from backend.routes import lessons_router, progress_router
from backend.utils import seed_database

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Python Learning Platform API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db = next(get_db())
seed_database(db)
db.close()

app.include_router(lessons_router)
app.include_router(progress_router)

@app.get("/")
def root():
    return {"message": "Python Learning Platform API"}
