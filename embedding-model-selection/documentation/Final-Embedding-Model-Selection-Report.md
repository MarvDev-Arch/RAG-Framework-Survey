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

## 4. Embedding Model Decision Guide

Based on the research and benchmark results, the following recommendations can guide model selection for different workloads.

### 1. English-only short-text search
**Recommended model: BAAI/bge-small-en-v1.5**

BGE is a practical option for English search applications where self-hosting and manageable infrastructure requirements are important. In this project, it achieved Recall@5 of 1.00 on the standard dataset and Recall@1 of 0.80 on the five hard queries.

### 2. English search with a lightweight local deployment
**Recommended model: intfloat/e5-small-v2**

E5-small-v2 is another suitable self-hosted option. It achieved Recall@5 of 1.00 and Recall@1 of 0.80 in the project benchmarks. Its measured execution times were lower than BGE in the recorded runs, although further repeated testing is needed before drawing general performance conclusions.

### 3. Multilingual search and RAG
**Candidate model: intfloat/multilingual-e5-small**

This model is worth evaluating when an application needs to search content written in different languages. It was identified during the research but was not benchmarked in this project. Testing with representative languages and queries is necessary before selecting it for production.

### 4. Managed embedding services
**Candidate model: Cohere embed-v4.0**

Cohere is an option for teams that prefer a hosted embedding service instead of managing the model locally. An earlier benchmark recorded Recall@5 of 1.00, but the result is provisional because a fresh run could not be completed due to an API authentication error.

### 5. Workloads prioritising further quality evaluation
**Candidate models: OpenAI and Voyage**

These models can be considered for applications with demanding retrieval-quality requirements. However, they were not successfully benchmarked in this project, so no performance ranking or recommendation based on measured results can be made.

### Summary

| Workload | Model to consider | Deployment |
|---|---|---|
| English-only short-text search | BGE-small-en-v1.5 | Self-hosted |
| English search with lightweight local deployment | E5-small-v2 | Self-hosted |
| Multilingual search and RAG | Multilingual-E5-small | Self-hosted |
| Managed embedding service | Cohere embed-v4.0 | Hosted |
| Further quality evaluation | OpenAI / Voyage | Hosted |

The final selection should consider retrieval quality, input length, language requirements, infrastructure, operational needs, and cost. The benchmark results in this project are based on a small test corpus and should not be treated as a guarantee of performance on large production datasets.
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
