import json
from pathlib import Path

import pytest

BASE_DIR = Path(__file__).resolve().parents[1]
CORPUS = BASE_DIR / "corpus" / "documents.json"
QUERIES = BASE_DIR / "queries" / "queries.json"
RESULTS = BASE_DIR / "results"


def load_json(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


@pytest.fixture
def documents():
    return load_json(CORPUS)


@pytest.fixture
def queries():
    return load_json(QUERIES)


@pytest.fixture
def bge_results():
    return load_json(RESULTS / "bge_benchmark_results.json")


@pytest.fixture
def cohere_results():
    return load_json(RESULTS / "cohere_benchmark_results.json")


def test_corpus_contains_15_documents(documents):
    assert len(documents) == 15


def test_queries_contain_15_entries(queries):
    assert len(queries) == 15


def test_document_ids_are_unique(documents):
    ids = [doc["id"] for doc in documents]
    assert len(ids) == len(set(ids))


def test_query_ids_are_unique(queries):
    ids = [query["id"] for query in queries]
    assert len(ids) == len(set(ids))


def test_all_documents_have_content(documents):
    assert all(doc.get("content", "").strip() for doc in documents)


def test_all_queries_have_text(queries):
    assert all(query.get("text", "").strip() for query in queries)


def test_all_queries_have_relevant_document_ids(queries):
    assert all(query.get("relevant_doc_ids") for query in queries)


def test_relevant_document_ids_exist(documents, queries):
    document_ids = {doc["id"] for doc in documents}
    for query in queries:
        assert set(query["relevant_doc_ids"]).issubset(document_ids)


def test_bge_uses_correct_model(bge_results):
    assert bge_results["model"] == "BAAI/bge-small-en-v1.5"


def test_cohere_uses_correct_model(cohere_results):
    assert cohere_results["model"] == "embed-v4.0"


def test_bge_recall_is_valid(bge_results):
    assert 0 <= bge_results["average_recall_at_5"] <= 1


def test_cohere_recall_is_valid(cohere_results):
    assert 0 <= cohere_results["average_recall_at_5"] <= 1


def test_bge_has_15_query_results(bge_results):
    assert len(bge_results["results"]) == 15


def test_cohere_has_15_query_results(cohere_results):
    assert len(cohere_results["results"]) == 15


def test_each_model_retrieves_at_most_five_documents(
    bge_results, cohere_results
):
    for result in bge_results["results"] + cohere_results["results"]:
        assert len(result["retrieved_documents"]) <= 5
