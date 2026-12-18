# Day 5 – Hosted Embedding Pipeline and Model Comparison

## Objective

The goal of Day 5 was to evaluate Cohere's hosted embedding model and compare its retrieval performance with the locally running BGE model.

## 1. Model Evaluated

- Provider: Cohere
- Model: embed-v4.0
- Model type: Hosted embedding API
- Dataset: 15 technical documents
- Queries: 15

## 2. Cohere Benchmark Results

The following results were obtained from an earlier successful benchmark run.

| Metric | Result |
|---|---:|
| Recall@5 | 1.00 |
| Document embedding time | 3.2191 seconds |
| Query embedding time | 0.7884 seconds |
| Retrieval time | 0.0284 seconds |

Note: These are previously recorded results. A fresh Day 5 benchmark run was unsuccessful because Cohere returned a 401 Unauthorized authentication error.

## 3. BGE vs Cohere Comparison

| Metric | BGE Small | Cohere |
|---|---:|---:|
| Model | bge-small-en-v1.5 | embed-v4.0 |
| Deployment | Local | Hosted |
| Documents | 15 | 15 |
| Queries | 15 | 15 |
| Recall@5 | 1.00 | 1.00 |
| Document embedding time | 0.5991s | 3.2191s |
| Query embedding time | 0.3033s | 0.7884s |
| Retrieval time | 0.0592s | 0.0284s |

Both models achieved Recall@5 of 1.00 on the test dataset. This is a useful initial result, although a larger dataset is needed for a stronger evaluation.

## 4. Authentication Challenge

During the latest Cohere benchmark attempt, the API returned a 401 Unauthorized error.

Although the API key was configured as an environment variable, Cohere did not accept the credential.

The issue prevented a fresh benchmark run. The previously recorded successful results were retained for comparison and clearly identified as earlier results.

## 5. Key Learnings

- Hosted embedding models depend on valid API credentials.
- Environment variables help keep credentials out of source code.
- Local models can run without depending on an external embedding API.
- Hosted models provide managed embedding services but introduce API and usage-cost considerations.
- Using the same documents and queries makes model comparisons more consistent.

## 6. Conclusion

The benchmark provided an initial comparison between BGE Small and Cohere embed-v4.0.

Both models recorded Recall@5 of 1.00 on the 15-query dataset. BGE ran locally, while Cohere provided a hosted embedding service.

The Cohere authentication issue remains unresolved, and its previous successful results require fresh validation.

**Day 5 Status: Documentation completed. Cohere authentication revalidation pending.**
