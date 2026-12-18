import sqlite3
import json
import os
from typing import List, Dict, Any, Optional

DB_PATH = os.path.join(os.path.dirname(__file__), "spatial_studio.db")

def get_db_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS knowledge_chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tenant_id TEXT NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding TEXT,
            metadata TEXT
        )
    """)
    conn.commit()
    
    # Check chunk count; if less than 15, re-seed with both sherlock and legacy chunks
    cursor.execute("SELECT COUNT(*) as count FROM knowledge_chunks")
    row = cursor.fetchone()
    if not row or row["count"] < 15:
        cursor.execute("DELETE FROM knowledge_chunks")
        seed_chunks = [
            # Sherlock AI Core Chunks (7 rich knowledge chunks)
            (
                "sherlock_core",
                "Company Overview & Architecture",
                "Sherlock AI provides institutional memory across financial models, IC memos, presentations, and spreadsheets with strict source-level RBAC for sherlockforwork.com, operating across institutional deal rooms with zero data leakage.",
                json.dumps([0.18, 0.89, 0.35, 0.76]),
                json.dumps({"category": "architecture", "domain": "sherlockforwork.com"})
            ),
            (
                "sherlock_core",
                "Multi-Format Document Ingestion & Table Parsing",
                "Extracts structured EBITDA tables, DCF assumptions, and slide footnotes from messy PDFs and .xlsx models with 99.8% table boundary recognition accuracy and exact coordinate mapping.",
                json.dumps([0.24, 0.82, 0.42, 0.69]),
                json.dumps({"category": "ingestion", "accuracy": "99.8%"})
            ),
            (
                "sherlock_core",
                "Citation-Grounded Cross-Document Synthesis",
                "Links every generated financial and strategic claim directly to exact document ID, page number, and cell coordinate (e.g., [DOC-8492 • Page 14 • Cell D22]), ensuring absolute auditability.",
                json.dumps([0.20, 0.86, 0.38, 0.72]),
                json.dumps({"category": "citations", "format": "[Doc ID • Page/Cell]"})
            ),
            (
                "sherlock_core",
                "Granular Permissions & PII/Deal Anonymization",
                "Protect pipeline automatically strips client identifiers, NDA parameters, and sensitive PII before cross-team search and vector indexing, enforcing strict row-level security.",
                json.dumps([0.22, 0.84, 0.40, 0.70]),
                json.dumps({"category": "protect", "security": "RBAC"})
            ),
            (
                "sherlock_core",
                "Automated Evaluation & Regression Harnesses",
                "Continuous golden-set precision/recall checks running across every embedding model or chunking update to prevent retrieval drift and verify cross-document factual alignment.",
                json.dumps([0.31, 0.64, 0.82, 0.46]),
                json.dumps({"category": "evaluation", "harness": "regression"})
            ),
            (
                "sherlock_core",
                "Sub-20ms Contiguous Embedding Cache",
                "Delivers 14ms median lookup latency vs 420ms cold vector DB queries using RAM-contiguous precomputed embeddings and LRU caching layers.",
                json.dumps([0.29, 0.67, 0.79, 0.48]),
                json.dumps({"category": "performance", "latency": "14ms"})
            ),
            (
                "sherlock_core",
                "Fail-Closed Confidence Gate",
                "Confidence gate enforces similarity threshold < 0.25 which triggers bounded 1-step query rewrite and blocks unverified hallucinations or speculative claims.",
                json.dumps([0.33, 0.61, 0.85, 0.44]),
                json.dumps({"category": "gate", "threshold": 0.25})
            ),
            # Additional contextual chunks for sherlock_core
            (
                "sherlock_core",
                "Institutional Deal Room Workflow Integration",
                "Seamlessly integrates with virtual data rooms (VDRs) and proprietary private equity document repositories for instant due diligence synthesis.",
                json.dumps([0.27, 0.68, 0.78, 0.50]),
                json.dumps({"category": "workflow", "vdr": "supported"})
            ),
            (
                "aerospace_bids",
                "$161M Aerospace 2025 Bid-and-Proposal Pain Point",
                "Addresses the $161M aerospace 2025 bid-and-proposal pain point where complex hardware proposals suffer from fragmented requirements, manual spreadsheet tracking, and costly requirement drift.",
                json.dumps([0.31, 0.64, 0.82, 0.46]),
                json.dumps({"category": "bids", "contract": "Aerospace $161M"})
            ),
            (
                "aerospace_bids",
                "75% Early-Stage Hardware Cost Lock-In",
                "Over 75% of aerospace hardware lifecycle costs are locked in during the early conceptual design phase. Lever’s deterministic constraint kernel prevents costly downstream engineering re-spins.",
                json.dumps([0.29, 0.67, 0.79, 0.48]),
                json.dumps({"category": "cost", "lock_in_pct": 75})
            ),
            (
                "sherlock_core",
                "Row-Level Permission Enforcement",
                "Enforces granular access controls at the chunk and cell level, ensuring junior analysts and senior partners see only authorized financial models.",
                json.dumps([0.78, 0.23, 0.58, 0.92]),
                json.dumps({"category": "permissions", "rls": "active"})
            ),
            (
                "sherlock_core",
                "Deterministic Ground-Truth Synthesis",
                "Synthesizes answers exclusively from retrieved chunks without speculative extrapolation, guaranteeing zero-hallucination outputs in financial reporting.",
                json.dumps([0.74, 0.25, 0.60, 0.88]),
                json.dumps({"category": "synthesis", "hallucination": "zero"})
            ),
            (
                "sherlock_core",
                "Enterprise Audit Logging & Telemetry",
                "Maintains immutable audit traces of every query, matched chunk, citation coordinate, and confidence score for compliance officers.",
                json.dumps([0.76, 0.21, 0.55, 0.90]),
                json.dumps({"category": "audit", "compliance": "immutable"})
            ),
            (
                "sherlock_core",
                "Multi-Model Vector Ingestion Engine",
                "Supports ingestion of diverse file types including PDF financial statements, Excel valuation models, Word IC memos, and PowerPoint pitch decks.",
                json.dumps([0.80, 0.20, 0.62, 0.94]),
                json.dumps({"category": "ingestion", "formats": "PDF, XLSX, DOCX, PPTX"})
            ),
            # Legacy Tenants for test compatibility
            (
                "optic_kernel",
                "Deterministic Physics-Aware Constraint Kernel",
                "Typed engineering graph and physics constraint propagation kernel: shifting an optical element by 1 inch deterministically recomputes coupled mass, f-number, optical thermal drift, and bill-of-materials (BOM).",
                json.dumps([0.76, 0.21, 0.55, 0.90]),
                json.dumps({"category": "physics", "kernel": "constraint_propagation"})
            ),
            (
                "agentpress",
                "Vector Knowledge Index v4",
                "Primary embedding space for tenant telemetry, autonomous agent orchestration, and behavioral analytics across distributed nodes.",
                json.dumps([0.15, 0.88, 0.32, 0.74]),
                json.dumps({"category": "telemetry", "version": "4.2"})
            ),
            (
                "timple_ai",
                "Timple Neural Synthesizer",
                "Advanced spatial AI agent framework for predictive workflow automation and real-time visualization dashboards.",
                json.dumps([0.31, 0.62, 0.84, 0.45]),
                json.dumps({"category": "ai_core", "framework": "Timple-v3"})
            )
        ]
        
        cursor.executemany("""
            INSERT INTO knowledge_chunks (tenant_id, title, content, embedding, metadata)
            VALUES (?, ?, ?, ?, ?)
        """, seed_chunks)
        conn.commit()
    conn.close()

def fetch_chunks_for_tenant(tenant_id: str) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    # Enforce strict row-level tenant isolation: WHERE tenant_id = ?
    cursor.execute("""
        SELECT id, tenant_id, title, content, embedding, metadata
        FROM knowledge_chunks
        WHERE tenant_id = ?
    """, (tenant_id.lower().strip(),))
    rows = cursor.fetchall()
    conn.close()
    
    results = []
    for r in rows:
        emb = []
        try:
            if r["embedding"]:
                emb = json.loads(r["embedding"])
        except Exception:
            emb = []
            
        meta = {}
        try:
            if r["metadata"]:
                meta = json.loads(r["metadata"])
        except Exception:
            meta = {}
            
        results.append({
            "chunk_id": r["id"],
            "tenant_id": r["tenant_id"],
            "title": r["title"],
            "content": r["content"],
            "embedding": emb,
            "metadata": meta
        })
    return results
