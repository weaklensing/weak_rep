from fastapi import FastAPI
from config.settings import settings
from app.api import llm, knowledge, mcp

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
)

app.include_router(llm.router)
app.include_router(knowledge.router)
app.include_router(mcp.router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to OpenCode LLM Router",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}
