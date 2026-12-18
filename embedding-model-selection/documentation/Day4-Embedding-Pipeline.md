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

