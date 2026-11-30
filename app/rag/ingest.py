import os
import glob
from typing import List, Dict, Any
from app.config import settings

def load_knowledge_docs() -> List[Dict[str, Any]]:
    """Loads markdown SOP documents from the knowledge base directory."""
    kb_dir = os.path.join(os.path.dirname(__file__), "knowledge_base")
    md_files = glob.glob(os.path.join(kb_dir, "*.md"))
    documents = []

    for file_path in md_files:
        filename = os.path.basename(file_path)
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Simple section chunker by '## '
        sections = content.split("## ")
        doc_title = sections[0].replace("# ", "").strip() if len(sections) > 0 else filename
        
        for i, sec in enumerate(sections[1:], start=1):
            lines = sec.strip().split("\n")
            sec_heading = lines[0].strip()
            sec_body = "\n".join(lines[1:]).strip()
            chunk_text = f"Document: {doc_title}\nSection: {sec_heading}\n\n{sec_body}"
            
            documents.append({
                "id": f"{filename}_{i}",
                "title": f"{doc_title} - {sec_heading}",
                "content": chunk_text,
                "source": filename,
                "category": filename.replace(".md", "").replace("_", " ").title()
            })
    return documents

def get_chroma_collection():
    """Initializes and returns the ChromaDB persistent collection."""
    try:
        import chromadb
        client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIR)
        collection = client.get_or_create_collection(name="it_knowledge_base")
        return collection
    except Exception as e:
        print(f"[ChromaDB] Initialization notice: {e}")
        return None

def ingest_kb():
    """Ingests and indexes IT knowledge documents into ChromaDB."""
    collection = get_chroma_collection()
    docs = load_knowledge_docs()
    
    if collection is None:
        print("[Ingest] ChromaDB client not ready; using memory index.")
        return len(docs)

    ids = [d["id"] for d in docs]
    documents = [d["content"] for d in docs]
    metadatas = [{"source": d["source"], "title": d["title"], "category": d["category"]} for d in docs]

    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )
    print(f"[Ingest] Successfully indexed {len(docs)} knowledge chunks into ChromaDB.")
    return len(docs)

if __name__ == "__main__":
    ingest_kb()
