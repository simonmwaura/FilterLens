from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import models
from .database.database import Base, engine
from .routes import classification, reports, reviews, uploads

Base.metadata.create_all(engine)
app = FastAPI(title="FilterLens API")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"],
                   allow_methods=["*"], allow_headers=["*"])

for module in (classification, uploads, reviews, reports):
    app.include_router(module.router, prefix="/api")
