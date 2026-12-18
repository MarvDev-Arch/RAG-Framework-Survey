\# Day 4: Practical Embedding Pipeline Implementation



\*\*Project:\*\* Embedding Model Selection  

\*\*Author:\*\* Ifeanyi Marvelous Akpati  

\*\*Date:\*\* 18 December 2026  

\*\*Embedding Model:\*\* BAAI/bge-small-en-v1.5  

\*\*Status:\*\* completed



\## 1. Objective



The objective of Day 4 is to build a practical embedding and retrieval pipeline using the BGE embedding model.



The implementation focuses on loading technical documents, converting them into numerical vectors, processing user queries and retrieving relevant documents based on semantic similarity.



\## 2. Activities Completed



\- Reviewed the existing BGE embedding implementation.

\- Activated the Python virtual environment.

\- Identified and resolved a missing pandas dependency.

\- Loaded the BGE embedding model successfully.

\- Loaded the existing technical document dataset.

\- Generated document and query embeddings.

\- Executed the retrieval benchmark.

\- Evaluated the results using Recall@5.

\- Saved benchmark results in JSON format.



\## 3. Model Configuration



| Configuration | Value |

|---|---|

| Model | BAAI/bge-small-en-v1.5 |

| Model type | Open-source embedding model |

| Vector dimensions | 384 |

| Documents | 15 |

| Queries | 15 |

| Similarity method | Cosine similarity |

| Evaluation metric | Recall@5 |



\## 4. Benchmark Results



| Performance Metric | Result |

|---|---:|

| Document embedding time | 0.5991 seconds |

| Query embedding time | 0.3033 seconds |

| Retrieval time | 0.0592 seconds |

| Recall@5 | 1.00 |



The benchmark achieved 100% Recall@5 on the current dataset.



This means that at least one relevant document was retrieved within the top five results for every test query.



These results apply to the current 15-document test dataset and should not be treated as a general performance guarantee.



\## 5. Dependency Issue



During execution, the benchmark initially returned:



`ModuleNotFoundError: No module named 'pandas'`



I resolved this by installing pandas in the active Python virtual environment.



The benchmark subsequently executed successfully.



\## 6. Generated Results



The benchmark results were saved to:



`results/bge\_benchmark\_results.json`



\## 7. Project Structure



The implementation uses the following project directories:



\- `corpus/` – Stores the technical documents.

\- `models/` – Contains the BGE embedding implementation.

\- `benchmark/` – Contains benchmark and retrieval scripts.

\- `results/` – Stores benchmark outputs.

\- `tests/` – Contains automated tests.

\- `screenshots/` – Stores practical implementation evidence.



\## 8. Screenshot Evidence



Screenshots for Day 4 are stored in:



`screenshots/day4/`



Evidence will include:



1\. BGE benchmark execution.

2\. Successful Recall@5 result.

3\. Embedding and retrieval performance metrics.

4\. Generated JSON benchmark results.

5\. Interactive BGE search application, once implemented and tested.



\## 9. Next Activities



\- Complete the reusable BGE search application.

\- Test interactive document retrieval with different questions.

\- Improve error handling and automated tests.

\- Implement the hosted Cohere retrieval pipeline.

\- Compare local and hosted embedding performance.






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

