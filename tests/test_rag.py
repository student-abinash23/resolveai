import pytest
from app.rag.chain import rag_pipeline

def test_rag_search_vpn():
    docs = rag_pipeline.search_kb("How do I fix VPN gateway unreachable error?", top_k=2)
    assert len(docs) > 0
    assert any("vpn" in d["source"].lower() or "vpn" in d["title"].lower() for d in docs)

def test_rag_search_battery():
    docs = rag_pipeline.search_kb("Swollen laptop battery trackpad", top_k=2)
    assert len(docs) > 0
    assert any("hardware" in d["source"].lower() or "battery" in d["content"].lower() for d in docs)

def test_rag_query_generation():
    result = rag_pipeline.query("How to reset password if locked out of Active Directory?")
    assert "answer" in result
    assert len(result["answer"]) > 20
    assert len(result["sources"]) > 0
