from fastapi import FastAPI
from app.routes import auth_routes, generate_routes
from app.database import Base, engine
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(title="AI Image-to-Story Generator")

# Create DB tables at startup
Base.metadata.create_all(bind=engine)

# Include routes
app.include_router(auth_routes.router, prefix="/auth", tags=["Auth"])
app.include_router(generate_routes.router, prefix="/generate", tags=["Generate"])
