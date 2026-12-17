import json
import os
import time
from pathlib import Path

import numpy as np
from openai import OpenAI
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parents[1]

CORPUS_FILE = BASE_DIR / "corpus" / "documents.json"
QUERIES_FILE = BASE_DIR / "queries" / "queries.json"
RESULTS_DIR = BASE_DIR / "results"

MODEL_NAME = "text-embedding-3-small"
TOP_K = 5


def load_data():
    with open(CORPUS_FILE, encoding="utf-8") as file:
        documents = json.load(file)

    with open(QUERIES_FILE, encoding="utf-8") as file:
        queries = json.load(file)

    return documents, queries


def calculate_recall_at_k(retrieved_ids, relevant_ids):
    found = len(set(retrieved_ids[:TOP_K]) & set(relevant_ids))
    return found / len(relevant_ids) if relevant_ids else 0.0


def run_benchmark():
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is not configured.")

    client = OpenAI()
    documents, queries = load_data()

    document_texts = [doc["content"] for doc in documents]
    document_ids = [doc["id"] for doc in documents]
    query_texts = [query["text"] for query in queries]

    print("Generating OpenAI document embeddings...")
    start = time.perf_counter()

    doc_response = client.embeddings.create(
        model=MODEL_NAME,
        input=document_texts
    )

    document_time = time.perf_counter() - start

    print("Generating OpenAI query embeddings...")
    start = time.perf_counter()

    query_response = client.embeddings.create(
        model=MODEL_NAME,
        input=query_texts
    )

    query_time = time.perf_counter() - start

    document_embeddings = np.array(
        [item.embedding for item in doc_response.data]
    )

    query_embeddings = np.array(
        [item.embedding for item in query_response.data]
    )

    print("Running retrieval evaluation...")
    start = time.perf_counter()

    similarities = cosine_similarity(
        query_embeddings,
        document_embeddings
    )

    retrieval_time = time.perf_counter() - start

    results = []

    for index, query in enumerate(queries):
        ranked_indices = np.argsort(similarities[index])[::-1][:TOP_K]

        retrieved_ids = [
            document_ids[i] for i in ranked_indices
        ]

        recall = calculate_recall_at_k(
            retrieved_ids,
            query["relevant_doc_ids"]
        )

        results.append({
            "query_id": query["id"],
            "query": query["text"],
            "relevant_documents": query["relevant_doc_ids"],
            "retrieved_documents": retrieved_ids,
            "recall_at_5": recall
        })

    average_recall = np.mean([
        result["recall_at_5"] for result in results
    ])

    total_tokens = (
        doc_response.usage.total_tokens
        + query_response.usage.total_tokens
    )

    output = {
        "model": MODEL_NAME,
        "total_documents": len(documents),
        "total_queries": len(queries),
        "top_k": TOP_K,
        "average_recall_at_5": round(float(average_recall), 4),
        "document_embedding_time_seconds": round(document_time, 4),
        "query_embedding_time_seconds": round(query_time, 4),
        "retrieval_time_seconds": round(retrieval_time, 4),
        "total_tokens_used": total_tokens,
        "results": results
    }

    RESULTS_DIR.mkdir(exist_ok=True)

    output_file = RESULTS_DIR / "openai_benchmark_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\n========== OPENAI BENCHMARK RESULTS ==========")
    print("Model:", MODEL_NAME)
    print("Documents:", len(documents))
    print("Queries:", len(queries))
    print("Recall@5:", round(float(average_recall), 4))
    print("Document embedding time:", round(document_time, 4), "seconds")
    print("Query embedding time:", round(query_time, 4), "seconds")
    print("Retrieval time:", round(retrieval_time, 4), "seconds")
    print("Total tokens used:", total_tokens)
    print("Results saved to:", output_file)
    print("================================================")


if __name__ == "__main__":
    run_benchmark()
