from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.auth import auth_router
from app.routes.material import material_router
from app.routes.user import user_router
from app.routes.sector import sector_router
from app.routes.holder import holder_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(material_router)
app.include_router(user_router)
app.include_router(sector_router)
app.include_router(holder_router)

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"]
)