from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
from app.api import questions, answers

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Q&A Service API",
    description="API service for questions and answers management",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(questions.router)
app.include_router(answers.router)


@app.get("/")
async def root():
    return {"message": "Q&A Service API", "version": "1.0.0"}


@app.on_event("startup")
async def startup():
    logger.info("Application started")


@app.on_event("shutdown")
async def shutdown():
    logger.info("Application shutdown")
