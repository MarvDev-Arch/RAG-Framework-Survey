# Day 3 – Practical Embedding Retrieval Benchmark

## 1. Objective

The objective was to implement a practical retrieval benchmark and compare an open-source embedding model with a hosted embedding service.

## 2. Models Tested

| Model | Provider | Deployment |
|---|---|---|
| BAAI/bge-small-en-v1.5 | BAAI | Local |
| embed-v4.0 | Cohere | Hosted API |

## 3. Dataset

- Documents: 15
- Queries: 15
- Retrieval method: Cosine similarity
- Evaluation metric: Recall@5

Both models were evaluated using the same documents and queries.

## 4. Benchmark Results

| Metric | BGE | Cohere |
|---|---:|---:|
| Recall@5 | 1.00 | 1.00 |
| Document embedding time | 0.5420s | 3.2191s |
| Query embedding time | 0.2051s | 0.7884s |
| Retrieval time | 0.0375s | 0.0284s |

## 5. Observations

Both models achieved 100% Recall@5 on the test dataset.

BGE generated document and query embeddings faster in this experiment. Cohere had a slightly lower retrieval computation time.

BGE runs locally, while Cohere requires an API connection.

## 6. Testing

A Pytest suite containing 15 tests was created to validate:

- Dataset structure and completeness.
- Unique document and query IDs.
- Relevant document references.
- Model identification.
- Recall@5 values.
- Benchmark result counts.
- Top-five retrieval limits.

## 7. Limitations

The benchmark uses a small dataset of 15 documents and 15 queries. The results are preliminary and should not be treated as proof of general model superiority.

The timing measurements were collected in one local environment and through one hosted API session. They are not a controlled latency comparison.

## 8. Conclusion

The practical experiment demonstrated how local and hosted embedding models can be evaluated using the same retrieval dataset.

Both models achieved the same Recall@5 score. BGE showed faster embedding generation in this experiment, while Cohere provided hosted embedding functionality.

A larger dataset with more challenging queries will be required for a stronger evaluation.

## 9. Files Generated

- corpus/documents.json
- queries/queries.json
- benchmark/retrieval_benchmark.py
- benchmark/cohere_benchmark.py
- benchmark/compare_models.py
- results/bge_benchmark_results.json
- results/cohere_benchmark_results.json
- results/model_comparison.json
- results/model_comparison.csv
- tests/test_retrieval_benchmark.py

## 10. Status

Day 3 practical benchmark and documentation prepared.
