# Embedding Model Selection

## Project Overview

This project explores different embedding models and evaluates their suitability for Retrieval-Augmented Generation (RAG) applications.

The research compares BGE, E5, Cohere, OpenAI, Voyage AI and Jina AI, focusing on retrieval quality, cost, performance, multilingual support and deployment options.

---

# Day 1 – Embedding Fundamentals and Practical Experiment

## Objective

The objective was to understand embedding models, their role in Retrieval-Augmented Generation (RAG), and how text can be converted into numerical vectors for semantic search.

## What I Learned

An embedding model converts text into numerical representations called vectors. These vectors help applications identify similarities between sentences based on their meaning rather than relying only on exact keyword matches.

## How Embeddings Work in RAG

1. Documents are loaded into the application.
2. Documents are divided into smaller chunks.
3. An embedding model converts the chunks into numerical vectors.
4. The vectors are stored in a vector database.
5. A user's question is converted into a vector.
6. Similarity search retrieves relevant document chunks.
7. The retrieved information is passed to an LLM to generate an answer.

## Practical Implementation

I installed Sentence Transformers and used the BGE model:

`BAAI/bge-small-en-v1.5`

Four sample sentences relating to Kubernetes, Python and Docker were converted into numerical vectors.

I used cosine similarity to compare the generated embeddings.

## Experiment Results

| Measurement | Result |
|---|---:|
| Model | BAAI/bge-small-en-v1.5 |
| Sentences tested | 4 |
| Vector dimensions | 384 |
| Highest similarity | 0.9414 |
| Lowest similarity | 0.5554 |

The two Kubernetes-related sentences recorded a similarity score of 0.9414, showing that the model recognised their closely related meanings.

## Key Learning Outcomes

- Understanding text embeddings and vector representations.
- Understanding semantic search.
- Learning how embeddings support RAG applications.
- Loading an open-weight embedding model.
- Generating 384-dimensional text vectors.
- Comparing sentence similarity using cosine similarity.

## Screenshots

Day 1 practical implementation and project setup screenshots are available in the `screenshots/day1/` directory.

## Conclusion

Day 1 provided practical experience with embedding models. I successfully loaded BGE-small-en-v1.5, converted sample sentences into vectors and compared their semantic similarity.

This provides the foundation for researching and benchmarking different embedding





# Day 2 – Embedding Model Comparison

## 1. Objective

The objective of this research is to compare six embedding model providers: BGE, E5, Cohere, OpenAI, Voyage AI and Jina AI.

The comparison focuses on embedding dimensions, maximum input length, multilingual support, benchmark performance, pricing and deployment options.

The goal is to understand the strengths and limitations of each model and identify which models are suitable for different RAG applications.

## 2. What is MTEB?

MTEB stands for Massive Text Embedding Benchmark.

It is a benchmark used to evaluate embedding models across different natural language processing tasks, including:

- Text retrieval
- Classification
- Clustering
- Reranking
- Semantic textual similarity

MTEB helps developers compare embedding models using standard evaluation datasets.

A higher score generally indicates better performance across the evaluated tasks. However, an overall MTEB score does not necessarily mean a model will perform best for every RAG application.

For this project, retrieval performance is particularly important because the main objective is to retrieve relevant documents based on user queries.

## 3. Feature Comparison Matrix

The following table compares the selected model versions.

| Feature | BGE | E5 | Cohere | OpenAI | Voyage | Jina |
|---|---|---|---|---|---|---|
| Selected model | bge-small-en-v1.5 | multilingual-e5-base | embed-v5.0-pro | text-embedding-3-small | voyage-4-large | jina-embeddings-v3 |
| Dimensions | 384 | 768 | 2048 default | 1536 | 1024 default | 1024 |
| Maximum input | 512 tokens | 512 tokens | 128K tokens | 8192 tokens | 32K tokens | 8192 tokens |
| Multilingual | English-focused | 100 languages | 100+ languages | Multilingual | Multilingual | 89 languages |
| MTEB score | 62.17 | Not verified | Not verified | 62.3 | Not verified | 65.52 |
| Price per 1M tokens | Free locally | Free locally | Verify current pricing | $0.02 | $0.12 | Verify current pricing |
| Self-hosting | Yes | Yes | Dedicated deployment options; no public weights | No | No for selected model | Yes, subject to licence |

**Benchmark note:** The BGE, OpenAI and Jina figures are reported English MTEB averages from their respective published evaluations. They are not necessarily from identical benchmark versions or evaluation settings. The missing scores have been left unverified rather than estimated.

**Pricing note:** Local inference for open-weight models has no API token charge, but computing infrastructure, electricity, storage and maintenance still have costs.

## 4. Individual Model Findings

### 4.1 BGE – BAAI

Selected model: `BAAI/bge-small-en-v1.5`

Specifications:

- Embedding dimension: 384.
- Maximum sequence length: 512 tokens.
- Language support: English-focused.
- MTEB English average: 62.17.
- MTEB retrieval score: 51.68.
- Open-weight model.
- Can be downloaded and run locally.

Advantages:

- Free local inference.
- Lightweight compared with larger embedding models.
- Suitable for small and medium-sized retrieval experiments.
- Does not require a paid embedding API.

Limitations:

- Limited input length.
- English-focused.
- Requires local computing resources.

### 4.2 E5 – Microsoft Research

Selected model: `intfloat/multilingual-e5-base`

Specifications:

- Embedding dimension: 768.
- Maximum sequence length: 512 tokens.
- Supports approximately 100 languages.
- Open-weight model.
- MIT licence.
- Can run locally using Sentence Transformers.

Advantages:

- Good multilingual support.
- Can be self-hosted.
- Useful for multilingual search and document retrieval.
- Suitable for experimentation without API charges.

Limitations:

- Shorter input length.
- Requires the correct `query:` and `passage:` prefixes for retrieval tasks.
- Requires local computing resources.

### 4.3 Cohere

Selected model: `embed-v5.0-pro`

Specifications:

- Default embedding dimension: 2048.
- Supports configurable dimensions: 256, 512, 768, 1024, 1536 and 2048.
- Maximum context length: 128K tokens.
- Supports more than 100 languages.
- Supports text, images and mixed text-and-image inputs.
- Available through Cohere API and dedicated deployment options.

Advantages:

- Long context window.
- Multilingual and multimodal support.
- Designed for enterprise retrieval.
- High-quality retrieval is a primary focus of the Pro variant.

Limitations:

- API usage may incur costs.
- Model weights are not publicly downloadable.
- Dedicated deployment options require additional infrastructure arrangements.

### 4.4 OpenAI

Selected model: `text-embedding-3-small`

Specifications:

- Default embedding dimension: 1536.
- Maximum input length: 8192 tokens.
- Supports multilingual embedding tasks.
- MTEB English score: 62.3.
- API pricing: $0.02
  
<img width="1917" height="1072" alt="day2-model-comparison" src="https://github.com/user-attachments/assets/b915006d-3c24-403f-abff-70703dccaa9e" />


<img width="1917" height="1065" alt="day2-model-research" src="https://github.com/user-attachments/assets/89d685a5-d257-43c1-ab29-4eb7603b0c6b" />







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



screenshots documentation


<img width="1917" height="1077" alt="embedding-model-selection_screenshots_day3_bge-benchmark-results" src="https://github.com/user-attachments/assets/a9204d52-d917-474a-a2ad-a74cff19b9f7" />
embedding-model-selection_screenshots_day3_bge-benchmark-results

<img width="1917" height="1077" alt="embedding-model-selection_screenshots_day3_cohere-benchmark-results" src="https://github.com/user-attachments/assets/37a6de93-6c7a-4010-9fa6-faa25a95692a" />
embedding-model-selection_screenshots_day3_cohere-benchmark-results

<img width="1917" height="1077" alt="embedding-model-selection_screenshots_day3_cohere-installation" src="https://github.com/user-attachments/assets/c7a428af-1ed8-46b8-b342-803ecb1322f7" />
embedding-model-selection_screenshots_day3_cohere-installation

<img width="1917" height="1077" alt="embedding-model-selection_screenshots_day3_model-comparison" src="https://github.com/user-attachments/assets/2dda9414-6e64-4b9a-8402-38409bfffba7" />
embedding-model-selection_screenshots_day3_model-comparison

<img width="1917" height="1077" alt="embedding-model-selection_screenshots_day3_pytest-results" src="https://github.com/user-attachments/assets/61d3b31b-9ff3-419e-9c93-124b4f2ae113" />
embedding-model-selection_screenshots_day3_pytest-results

<img width="1917" height="1077" alt="embedding-model-selection_screenshots_day3_pytest-results png1" src="https://github.com/user-attachments/assets/d8f01d93-36a0-4277-b3d5-b7a4e6534b38" />

embedding-model-selection_screenshots_day3_pytest-results.png1



## 10. Status

Day 3 practical benchmark and documentation prepared.


