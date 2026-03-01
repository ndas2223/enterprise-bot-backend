from fastapi import FastAPI
from app.core.database import engine, Base
import app.models.question_flows

# Import models so tables get created
from app.models import roles, users, modules, data_sources, questions

# Import routes
from app.api.routes import auth, admin, bot

# Create FastAPI app FIRST
app = FastAPI(title="Enterprise Non-AI Data Bot")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables
Base.metadata.create_all(bind=engine)

# Include routers AFTER app is defined
app.include_router(auth.router)
app.include_router(admin.router)
app.include_router(bot.router)


@app.get("/")
def root():
    return {"status": "Backend Running Successfully"}