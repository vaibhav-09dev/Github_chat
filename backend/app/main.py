from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from app.routes.chat import router as chat_router
from app.routes.ingest import router as ingest_router

app = FastAPI(
    title="Git Chat API",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # dev ke liye
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
#
app.include_router(chat_router)
app.include_router(ingest_router)


@app.get("/")
def home():
    return {"message": "Git Chat API is running 🚀"}