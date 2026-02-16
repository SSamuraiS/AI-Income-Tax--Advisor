from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import tax, chat

app = FastAPI(
    title="Indian AI Tax Advisor",
    version="1.0.0"
)

# Add CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tax.router, prefix="/api")
app.include_router(chat.router, prefix="/api")

@app.get("/")
def health_check():
    return {"status": "Backend running"}
