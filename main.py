from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.router import router

app = FastAPI(
    title="Resume-JD Matching Tool API",
    description="Backend API powered by FastAPI and Gemini API to match resumes with Job Descriptions.",
    version="1.0.0"
)

# Configure CORS to allow the frontend React app to connect securely
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for local development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the router containing our match and health endpoints
app.include_router(router)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the Resume-JD Matching Tool API",
        "docs_url": "/docs",
        "health_check": "/api/health"
    }

if __name__ == "__main__":
    import uvicorn
    # Start the server locally on port 8000 with auto-reload enabled
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
