import os
from typing import List, Dict, Any
from app.config import settings
from app.rag.ingest import get_chroma_collection, load_knowledge_docs

class RAGPipeline:
    def __init__(self):
        self.collection = get_chroma_collection()
        self.cached_docs = load_knowledge_docs()

    def search_kb(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        if self.collection is not None:
            try:
                results = self.collection.query(
                    query_texts=[query],
                    n_results=min(top_k, len(self.cached_docs))
                )
                retrieved = []
                if results and "documents" in results and results["documents"]:
                    docs = results["documents"][0]
                    metas = results["metadatas"][0] if "metadatas" in results else [{}] * len(docs)
                    for doc, meta in zip(docs, metas):
                        retrieved.append({
                            "title": meta.get("title", "IT Support SOP"),
                            "source": meta.get("source", "Knowledge Base"),
                            "content": doc
                        })
                    if retrieved:
                        return retrieved
            except Exception as e:
                print(f"[RAG] Chroma retrieval fallback: {e}")

        query_words = set(query.lower().split())
        scored_docs = []
        for doc in self.cached_docs:
            score = sum(1 for w in query_words if w in doc["content"].lower() or w in doc["title"].lower())
            scored_docs.append((score, doc))

        scored_docs.sort(key=lambda x: x[0], reverse=True)
        return [
            {"title": d["title"], "source": d["source"], "content": d["content"]} 
            for _, d in scored_docs[:top_k]
        ]

    def generate_solution(self, query: str, context_docs: List[Dict[str, Any]]) -> str:
        context_text = "\n\n---\n\n".join(
            [f"Source: {d['source']} ({d['title']})\n{d['content']}" for d in context_docs]
        )

        prompt = f"""You are ResolveAI, an intelligent tier-1 IT Service Desk assistant.
Use the following official IT Standard Operating Procedures (SOPs) to provide a clear, step-by-step troubleshooting solution for the user's issue.
If the solution is not covered in the context, provide standard IT troubleshooting advice and recommend escalating to the Service Desk.

Context:
{context_text}

Employee Query:
{query}

Resolution Steps:"""

        api_key = settings.GEMINI_API_KEY or os.getenv("GEMINI_API_KEY", "")

        if api_key:
            # 1. Try modern google.genai SDK
            try:
                from google import genai
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model=settings.GEMINI_MODEL,
                    contents=prompt,
                )
                if response and response.text:
                    return response.text.strip()
            except Exception as e:
                print(f"[Google GenAI] Attempt 1 notice: {e}")

            # 2. Try LangChain Google GenAI fallback
            try:
                from langchain_google_genai import ChatGoogleGenerativeAI
                llm = ChatGoogleGenerativeAI(
                    model=settings.GEMINI_MODEL,
                    google_api_key=api_key,
                    temperature=0.2
                )
                res = llm.invoke(prompt)
                return res.content.strip()
            except Exception as e:
                print(f"[LangChain Gemini] Attempt 2 notice: {e}")

        # Fallback formatting if API unavailable
        sources_str = ", ".join(set(d['source'] for d in context_docs))
        synthesis = f"**Suggested Automated Troubleshooting (Based on {sources_str}):**\n\n"
        for doc in context_docs:
            synthesis += f"**From {doc['title']}:**\n"
            lines = [l for l in doc['content'].split("\n") if l.strip() and not l.startswith("Document:") and not l.startswith("Section:")]
            synthesis += "\n".join(lines[:6]) + "\n\n"
        synthesis += "\n*Note: To enable generative dynamic responses, provide your GEMINI_API_KEY in .env.*"
        return synthesis

    def query(self, user_query: str) -> Dict[str, Any]:
        docs = self.search_kb(user_query, top_k=2)
        answer = self.generate_solution(user_query, docs)
        return {
            "query": user_query,
            "answer": answer,
            "sources": [{"title": d["title"], "source": d["source"]} for d in docs],
            "confidence": "High" if len(docs) > 0 else "Medium"
        }

rag_pipeline = RAGPipeline()
