from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from database import connect_to_mongo, close_mongo_connection
from routes import user, admin


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await connect_to_mongo()
    yield
    # Shutdown
    await close_mongo_connection()


app = FastAPI(
    title="Service Request API",
    description="API for plumber and electrician service requests",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(user.router)
app.include_router(admin.router)


@app.get("/")
async def root():
    return {
        "message": "Service Request API",
        "version": "1.0.0",
        "endpoints": {
            "user": "/api/user",
            "admin": "/api/admin",
            "docs": "/docs"
        }
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    # Server is accessible on your local network at http://172.25.41.220:8000
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
