from fastapi import APIRouter
from app.schemas import AskAssistantRequest, AskAssistantResponse
from app.rag.chain import rag_pipeline
from app.rag.ingest import ingest_kb

router = APIRouter(prefix="/api/assistant", tags=["Knowledge Assistant"])

@router.post("/ask", response_model=AskAssistantResponse)
def ask_assistant(req: AskAssistantRequest):
    """
    Submits a natural language IT support inquiry to the RAG pipeline.
    Retrieves grounded documentation from ChromaDB and generates step-by-step resolution.
    """
    result = rag_pipeline.query(req.query)
    return AskAssistantResponse(
        query=result["query"],
        answer=result["answer"],
        sources=result["sources"],
        confidence=result.get("confidence", "High")
    )

@router.post("/reindex")
def reindex_knowledge_base():
    """Forces re-ingestion of knowledge base markdown documents into ChromaDB."""
    count = ingest_kb()
    return {"message": f"Successfully re-indexed {count} knowledge documents."}
