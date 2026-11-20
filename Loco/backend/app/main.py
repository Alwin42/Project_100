from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, users, dashboard , workers , admin

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Loco API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])
app.include_router(workers.router, prefix="/api/workers", tags=["Workers"])  
app.include_router(admin.router, prefix="/api/admin", tags=["Admin"])



def read_root():
    return {"message": "Welcome to Loco API"}