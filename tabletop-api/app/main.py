from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import client

from app.routes.auth import router as auth_router
from app.routes.category import router as category_router
from app.routes.menu import router as menu_router
from app.routes.cart import router as cart_router
from app.routes.order import router as order_router
from app.routes.admin import router as admin_router

app = FastAPI(
    title="TableTop API",
    version="1.0.0",
    description="A Mini Restaurant Ordering System API"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_db_client():
    try:
        await client.admin.command("ping")
        print("✅ Connected to MongoDB Atlas Successfully!")
    except Exception as e:
        print("❌ MongoDB Connection Failed")
        print(e)


@app.get("/", tags=["Home"])
async def home():
    return {
        "message": "Welcome to TableTop API",
        "status": "Running Successfully"
    }


# Register Routers
app.include_router(auth_router)
app.include_router(category_router)
app.include_router(menu_router)
app.include_router(cart_router)
app.include_router(order_router)
app.include_router(admin_router)