import json
import os
import time
from pathlib import Path

import cohere
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parents[1]

CORPUS_FILE = BASE_DIR / "corpus" / "documents.json"
QUERIES_FILE = BASE_DIR / "queries" / "queries.json"
RESULTS_DIR = BASE_DIR / "results"

MODEL_NAME = "embed-v4.0"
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
    api_key = os.getenv("COHERE_API_KEY")

    if not api_key:
        raise RuntimeError("COHERE_API_KEY is not configured.")

    client = cohere.ClientV2(api_key=api_key)
    documents, queries = load_data()

    document_texts = [doc["content"] for doc in documents]
    document_ids = [doc["id"] for doc in documents]
    query_texts = [query["text"] for query in queries]

    print("Generating Cohere document embeddings...")
    start = time.perf_counter()

    doc_response = client.embed(
        model=MODEL_NAME,
        texts=document_texts,
        input_type="search_document",
        embedding_types=["float"]
    )

    document_time = time.perf_counter() - start

    print("Generating Cohere query embeddings...")
    start = time.perf_counter()

    query_response = client.embed(
        model=MODEL_NAME,
        texts=query_texts,
        input_type="search_query",
        embedding_types=["float"]
    )

    query_time = time.perf_counter() - start

    document_embeddings = np.array(doc_response.embeddings.float_)
    query_embeddings = np.array(query_response.embeddings.float_)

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

    output = {
        "model": MODEL_NAME,
        "provider": "Cohere",
        "total_documents": len(documents),
        "total_queries": len(queries),
        "top_k": TOP_K,
        "average_recall_at_5": round(float(average_recall), 4),
        "document_embedding_time_seconds": round(document_time, 4),
        "query_embedding_time_seconds": round(query_time, 4),
        "retrieval_time_seconds": round(retrieval_time, 4),
        "results": results
    }

    RESULTS_DIR.mkdir(exist_ok=True)

    output_file = RESULTS_DIR / "cohere_benchmark_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\n========== COHERE BENCHMARK RESULTS ==========")
    print("Model:", MODEL_NAME)
    print("Documents:", len(documents))
    print("Queries:", len(queries))
    print("Recall@5:", round(float(average_recall), 4))
    print("Document embedding time:", round(document_time, 4), "seconds")
    print("Query embedding time:", round(query_time, 4), "seconds")
    print("Retrieval time:", round(retrieval_time, 4), "seconds")
    print("Results saved to:", output_file)
    print("===============================================")


if __name__ == "__main__":
    run_benchmark()
