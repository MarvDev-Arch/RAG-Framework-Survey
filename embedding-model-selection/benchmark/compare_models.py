import json
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RESULTS_DIR = BASE_DIR / "results"


def load_result(filename):
    path = RESULTS_DIR / filename

    with open(path, encoding="utf-8") as file:
        return json.load(file)


bge = load_result("bge_benchmark_results.json")
cohere = load_result("cohere_benchmark_results.json")

comparison = [
    {
        "metric": "Model",
        "BGE": bge["model"],
        "Cohere": cohere["model"]
    },
    {
        "metric": "Documents",
        "BGE": bge["total_documents"],
        "Cohere": cohere["total_documents"]
    },
    {
        "metric": "Queries",
        "BGE": bge["total_queries"],
        "Cohere": cohere["total_queries"]
    },
    {
        "metric": "Recall@5",
        "BGE": bge["average_recall_at_5"],
        "Cohere": cohere["average_recall_at_5"]
    },
    {
        "metric": "Document embedding time (seconds)",
        "BGE": bge["document_embedding_time_seconds"],
        "Cohere": cohere["document_embedding_time_seconds"]
    },
    {
        "metric": "Query embedding time (seconds)",
        "BGE": bge["query_embedding_time_seconds"],
        "Cohere": cohere["query_embedding_time_seconds"]
    },
    {
        "metric": "Retrieval time (seconds)",
        "BGE": bge["retrieval_time_seconds"],
        "Cohere": cohere["retrieval_time_seconds"]
    },
    {
        "metric": "Hosting",
        "BGE": "Local",
        "Cohere": "Cloud API"
    }
]

json_path = RESULTS_DIR / "model_comparison.json"

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(comparison, file, indent=4)

csv_path = RESULTS_DIR / "model_comparison.csv"

with open(csv_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["metric", "BGE", "Cohere"]
    )
    writer.writeheader()
    writer.writerows(comparison)

print("\n========== MODEL COMPARISON ==========")

for row in comparison:
    print(f"{row['metric']}: BGE={row['BGE']} | Cohere={row['Cohere']}")

print("\nComparison files generated successfully.")
print("JSON:", json_path)
print("CSV:", csv_path)
