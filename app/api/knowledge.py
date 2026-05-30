from fastapi import APIRouter, HTTPException
from app.models.schemas import KnowledgeRequest, KnowledgeQuery, KnowledgeResponse
from app.services.knowledge_service import knowledge_service

router = APIRouter(prefix="/knowledge", tags=["Knowledge Base"])


@router.post("/documents")
async def add_documents(request: KnowledgeRequest):
    try:
        return knowledge_service.add_documents(
            collection_name=request.collection_name,
            documents=request.documents,
            metadatas=request.metadatas
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/query", response_model=KnowledgeResponse)
async def query_knowledge(request: KnowledgeQuery):
    try:
        return knowledge_service.query(
            collection_name=request.collection_name,
            query_text=request.query,
            n_results=request.n_results
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/collections")
async def list_collections():
    try:
        return {"collections": knowledge_service.list_collections()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/collections/{collection_name}")
async def delete_collection(collection_name: str):
    try:
        return knowledge_service.delete_collection(collection_name)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
