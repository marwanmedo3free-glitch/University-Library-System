
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import books, members, publishers, loans ,reservations ,dashboard
app = FastAPI(
    title="University Library Management System",
    description="API for managing books, members, loans, and reservations",
    version="1.0.0"
)


app.include_router(books.router)
app.include_router(members.router)
app.include_router(publishers.router)
app.include_router(loans.router)
app.include_router(reservations.router)
app.include_router(dashboard.router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to University Library Management System",
        "status": "Running"
    }
