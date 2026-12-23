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







## 3. Practical Implementation and Retrieval Benchmark

A shared technical corpus containing 15 documents and 15 standard queries was used to evaluate embedding models. The same dataset was used for BGE and E5 to support a consistent comparison.

### 3.1 Models Tested

| Model | Provider | Deployment |
|---|---|---|
| BAAI/bge-small-en-v1.5 | BAAI | Local |
| intfloat/e5-small-v2 | Microsoft | Local |
| embed-v4.0 | Cohere | Hosted API |

### 3.2 Standard Benchmark Results

The standard benchmark used 15 technical documents, 15 queries, cosine similarity and Recall@5.

| Metric | BGE Small | E5 Small v2 |
|---|---:|---:|
| Recall@5 | 1.00 | 1.00 |
| Document embedding time | 0.5991s | 0.1897s |
| Query embedding time | 0.3033s | 0.0914s |
| Retrieval time | 0.0592s | 0.0161s |

Both models achieved Recall@5 of 1.00 on the standard dataset.

The recorded E5 execution times were lower than BGE in this run. However, these are single-run measurements and should not be treated as proof that E5 will always be faster.

### 3.3 Hosted Model Results – Cohere

The Cohere benchmark used `embed-v4.0`.

| Metric | Result |
|---|---:|
| Recall@5 | 1.00 |
| Document embedding time | 3.2191s |
| Query embedding time | 0.7884s |
| Retrieval time | 0.0284s |

These figures came from an earlier successful benchmark. A later attempt to rerun the benchmark returned a 401 Unauthorized authentication error. The results are therefore provisional and require fresh validation.

### 3.4 Hard Query Benchmark – Recall@1

To address the limitation of the standard dataset, five more challenging queries were created. These queries used alternative wording and less direct keyword overlap with the relevant documents.

Both BGE and E5 were evaluated using the same five hard queries.

| Model | Correct top-1 results | Recall@1 |
|---|---:|---:|
| BGE Small | 4 out of 5 | 0.80 |
| E5 Small v2 | 4 out of 5 | 0.80 |

Both models achieved 80% Recall@1.

#### H01 – Retrieval Ranking Analysis

The first hard query asked how an engineering team could recreate its cloud environment consistently without manually setting up every resource.

The expected relevant document was `DOC003` (Terraform).

- BGE ranked `DOC009` first and `DOC003` second.
- E5 ranked `DOC008` first and `DOC003` second.

Both models retrieved the correct Terraform document at rank two but did not place it first.

This result shows why Recall@1 is useful alongside Recall@5: it helps identify cases where the correct document is retrieved but is not ranked as the most relevant result.

### 3.5 Benchmark Observations

- BGE and E5 both achieved Recall@5 of 1.00 on the standard dataset.
- Both achieved Recall@1 of 0.80 on the five hard queries.
- E5 recorded lower embedding and retrieval times in the measured run, but repeated testing is needed for a reliable performance comparison.
- Cohere previously achieved Recall@5 of 1.00, but its result requires fresh validation.
- The hard-query experiment exposed a ranking weakness that was not apparent from the standard Recall@5 result.

### 3.6 Limitations

The benchmark uses a small dataset of 15 documents, 15 standard queries and five hard queries. The results are preliminary and should not be treated as proof of general model superiority.

Timing measurements were collected in one environment and are not based on repeated controlled experiments. Cohere's earlier results could not be freshly reproduced because of an authentication error.

OpenAI's benchmark was attempted using `text-embedding-3-small`, but the request returned a 429 error because the account had no remaining API credits.

### 3.7 Conclusion

The practical experiments provided a comparison of two locally running embedding models, BGE and E5, alongside an earlier hosted Cohere benchmark.

BGE and E5 achieved the same Recall@5 and Recall@1 scores in the respective tests. The hard-query experiment also showed that both models can retrieve a relevant document without necessarily ranking it first.

A larger corpus, more challenging queries and repeated performance measurements would provide stronger evidence for production model selection.


<img width="1917" height="1077" alt="01-e5-benchmark-execution" src="https://github.com/user-attachments/assets/7d933f05-a200-425c-88cd-e69cdbe7c186" />
01-e5-benchmark-execution
<img width="1917" height="1077" alt="07-hard-query-bge-e5-recall-at-" src="https://github.com/user-attachments/assets/ee0a08fa-aa92-4c97-98cc-bc659274ec15" />
07-hard-query-bge-e5-recall-at-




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



# Day 4 – Embedding Pipeline Implementation

**Project:** Embedding Model Selection  
**Author:** Ifeanyi Marvelous Akpati  
**Model:** BAAI/bge-small-en-v1.5  
**Status:** Completed

## 1. Objective

The objective of Day 4 was to build and validate an embedding pipeline using the BGE Small embedding model. The pipeline was tested with the existing document corpus and query dataset.

## 2. Implementation

The BGE model used was:

`BAAI/bge-small-en-v1.5`

The implementation involved:

- Loading the existing document corpus.
- Generating document embeddings.
- Converting user queries into embeddings.
- Comparing query and document vectors using similarity.
- Retrieving the top five relevant documents.
- Measuring embedding and retrieval execution times.
- Saving benchmark results in JSON format.

## 3. Dataset

The benchmark used the existing project dataset:

| Item | Quantity |
|---|---:|
| Technical documents | 15 |
| Test queries | 15 |
| Retrieval results | Top 5 |
| Evaluation metric | Recall@5 |

## 4. Benchmark Results

The benchmark was successfully executed using the BGE Small model.

| Metric | Result |
|---|---:|
| Model | BAAI/bge-small-en-v1.5 |
| Documents | 15 |
| Queries | 15 |
| Recall@5 | 1.00 |
| Document embedding time | 0.5991 seconds |
| Query embedding time | 0.3033 seconds |
| Retrieval time | 0.0592 seconds |

The model achieved a Recall@5 of 1.00, meaning that all relevant documents in the test dataset were retrieved within the top five results.

These results apply to the current test dataset and do not guarantee the same performance on larger datasets.

## 5. Results Storage

The benchmark results were saved to:

`results/bge_benchmark_results.json`

This file stores the measured results for future comparison with hosted embedding models.

## 6. Challenges Encountered

During implementation, I encountered a missing pandas dependency when running the benchmark.

I resolved this by installing pandas in the active Python virtual environment:

`python -m pip install pandas`

After installation, I reran the benchmark successfully.

## 7. What I Learned

- How to generate document embeddings using BGE.
- How to convert search queries into vectors.
- How semantic similarity supports document retrieval.
- How Recall@5 measures retrieval performance.
- How to measure embedding and retrieval execution time.
- How to save benchmark results for later comparison.

## 8. Day 4 Outcome

The BGE embedding benchmark executed successfully using 15 documents and 15 queries.

The model achieved Recall@5 of 1.00, and the benchmark results were saved for comparison with Cohere and other embedding models.

**Day 4 completed successfully.**




screenshots

<img width="1917" height="1077" alt="day4-bge-embedding-script-inspection png" src="https://github.com/user-attachments/assets/4163ba16-def6-4ad3-8dc3-7f623dcf56dd" />
day4-bge-embedding-script-inspection.png.

<img width="1917" height="1077" alt="Day4-Embedding-Pipeline-Benchmark-Results" src="https://github.com/user-attachments/assets/f542dfce-8c8c-4991-a2b1-86dcb87235e8" />
Day4-Embedding-Pipeline-Benchmark-Results
<img width="1917" height="1077" alt="Day4-Embedding-Pipeline-Implementation" src="https://github.com/user-attachments/assets/1cf4d451-0954-422f-8ecb-a95496ce9112" />
Day4-Embedding-Pipeline-Implementation





\## 10. Conclusion



The BGE embedding benchmark was successfully executed after resolving the missing dependency.



The model achieved a Recall@5 score of 1.00 using 15 technical documents and 15 test queries.



Day-4 Completed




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








# Embedding Model Selection – Final Project Summary

**Assignment:** Embedding Model Selection: BGE, E5, Cohere, OpenAI, Voyage  
**Prepared by:** Ifeanyi Marvelous Akpati  
**Project:** Glynav.Ai  
**Submission Deadline:** 23 December 2026

## 1. Project Overview

The objective of this assignment was to evaluate different embedding models and understand their performance, cost, deployment options, and suitability for different Retrieval-Augmented Generation (RAG) workloads.

The models covered in the research were:

- BGE
- E5
- Cohere
- OpenAI
- Voyage
- Jina

The work combined technical research, practical implementation, retrieval benchmarking, automated testing, and documentation.

## 2. Model Comparison and Research

A feature comparison was prepared for the six embedding model families. The comparison considers the following areas:

- Embedding dimensions
- Maximum input length
- Multilingual support
- MTEB benchmark score
- Cost per one million tokens
- Whether the model can be self-hosted

The research also considers the strengths, limitations, deployment options, and practical use cases of each model.

Where pricing or benchmark figures could not be independently verified, they are identified as estimates or requiring verification rather than presented as confirmed values.

## 3. Practical Implementation and Retrieval Benchmark

A shared technical corpus containing 15 documents and 15 queries was created. The same dataset was used to evaluate the models so that their retrieval performance could be compared consistently.

### BGE – Open-source model

- Model: `BAAI/bge-small-en-v1.5`
- Documents: 15
- Queries: 15
- Recall@5: 1.00
- Document embedding time: 0.5991 seconds
- Query embedding time: 0.3033 seconds
- Retrieval time: 0.0592 seconds

The BGE pipeline was successfully executed locally, and its benchmark results were saved in JSON format.

### Cohere – Hosted model

- Model: `embed-v4.0`
- Documents: 15
- Queries: 15
- Recall@5: 1.00
- Document embedding time: 3.2191 seconds
- Query embedding time: 0.7884 seconds
- Retrieval time: 0.0284 seconds

These figures came from an earlier successful benchmark run. A later attempt to rerun the benchmark returned a 401 Unauthorized error because of an API key configuration issue. The earlier result is therefore retained with this limitation clearly stated.

### OpenAI

The OpenAI embedding benchmark was attempted using `text-embedding-3-small`. The request returned a 429 error because the account had no remaining API credits. The limitation was documented, and the project continued without adding funds.

## 4. Decision Guide

The research provides guidance on selecting embedding models based on workload:

- **Short-text search:** Consider models that provide good retrieval quality with low latency and manageable cost.
- **Long-document RAG:** Consider input-length limits, retrieval quality, embedding dimensions, and processing requirements.
- **Multilingual workloads:** Prioritise models with strong multilingual support and suitable benchmark performance.
- **Cost-sensitive deployments:** Consider open-source models that can be self-hosted.
- **Managed deployments:** Consider hosted models where API availability and operational convenience are important.

The final choice should depend on the workload, available infrastructure, quality requirements, and budget.

## 5. Automated Testing

A focused Pytest test suite containing 15 tests was created for the retrieval benchmark.

The tests cover important areas of the retrieval workflow, including input handling, document and query processing, ranking, and Recall@5 calculations.

**Recorded test result:** 15 passed.

## 6. Challenges Faced and Resolutions

| Challenge | Resolution |
|---|---|
| Missing Pandas dependency | Installed Pandas and confirmed the benchmark could run. |
| Missing Cohere package | Installed the Cohere Python SDK. |
| Model download and caching delays | Allowed the model download to complete and confirmed that BGE worked locally. |
| Cohere 401 authentication error | Reviewed the API configuration and attempted secure key setup. The latest rerun remained unsuccessful, so the earlier successful result was retained with a clear limitation. |
| OpenAI 429 error | Documented the account credit limitation and continued without adding funds. |
| Git push rejected because the remote repository had new changes | Ran `git pull --rebase origin main` and successfully pushed the changes afterwards. |
| Keeping benchmark results consistent | Used the same 15 documents and 15 queries for the BGE and Cohere benchmark runs. |

## 7. Key Lessons Learned

- Embedding models convert text into numerical vectors that capture semantic meaning.
- Different models have different strengths in retrieval quality, speed, cost, and multilingual support.
- Recall@5 helps measure whether relevant documents appear among the top five search results.
- Open-source models provide more control over deployment, while hosted models reduce infrastructure management.
- API credentials must be configured securely and should never be exposed in source code or GitHub.
- Automated tests help confirm that retrieval logic works as expected.
- Using the same corpus and queries makes model comparisons more meaningful.

## 8. Daily Progress and Repository Updates

The assignment was documented progressively, with separate documentation for the daily work.

The documentation covers:

- Day 1: Embedding fundamentals and BGE experiment.
- Day 2: Embedding model comparison and research.
- Day 3: Retrieval benchmark and automated tests.
- Day 4: Local BGE embedding pipeline.
- Day 5: Hosted Cohere embedding pipeline.

The mentor's daily check-in requirement is to report:
1. The commit SHA or file path.
2. What was attempted.
3. What worked or failed.

Verified repository milestones include:

- Day 1: `b6ba007` – Embedding fundamentals and BGE experiment.
- Day 3: `fb38355` – Retrieval benchmark and tests.
- Day 4 and Day 5: `feeb13e` – Embedding pipeline documentation and BGE results.

## 9. Final Deliverables Checklist

The final submission should contain:

- [x] Feature comparison covering BGE, E5, Cohere, OpenAI, Voyage, and Jina.
- [x] Comparison criteria covering dimensions, maximum input length, multilingual support, MTEB, pricing, and self-hosting.
- [x] Shared corpus containing 15 documents and 15 queries.
- [x] Retrieval benchmark using an open-source model.
- [x] Hosted-model benchmark results, with the Cohere rerun limitation disclosed.
- [x] Recall@5 measurements.
- [x] Decision guide for short-text search, long-document RAG, and multilingual workloads.
- [x] 15 focused Pytest tests, with 15 passing in the recorded run.
- [x] Daily technical documentation.
- [x] Challenges, resolutions, and lessons learned.

**Final verification still required:** Confirm that the model comparison JSON and CSV files are present, review the final report and README, and ensure all expected files are pushed to GitHub.

## 10. Conclusion

This assignment provided practical experience in researching, implementing, and evaluating embedding models for RAG applications.

The work demonstrated how to generate embeddings locally, use a hosted embedding service, measure retrieval performance, write automated tests, and compare models based on practical requirements.

The main takeaway is that there is no single best embedding model for every workload. The right choice depends on retrieval quality, cost, input length, language support, deployment requirements, and the needs of the application.

**GitHub Repository:**  
https://github.com/MarvDev-Arch/RAG-Framework-Survey/blob/main/embedding-model-selection/documentation/Final-Embedding-Model-Selection-Report.md



