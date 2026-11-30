# Day 5: RAG Framework Testing Results

**Project:** RAG Framework Survey  
**Date:** 30 November 2026  
**Author:** Ifeanyi Marvelous Akpati

## 1. Testing Objective

The objective was to compare the practical retrieval capabilities of LangChain, Haystack, LlamaIndex and LlamaStack using the same document and test questions.

## 2. Test Environment

| Item | Configuration |
|---|---|
| Programming language | Python |
| IDE | Visual Studio Code |
| Operating system | Windows 11 |
| Embedding model | all-MiniLM-L6-v2 |
| Sample document | rag-introduction.txt |
| Test questions | test-questions.txt |
| Vector storage | FAISS / In-memory / Vector index |

## 3. Test Questions

The following questions were used:

1. What is Retrieval-Augmented Generation (RAG)?
2. What are embeddings?
3. What is the purpose of a vector database?

## 4. Testing Results

| Framework | Document Loading | Retrieval Execution | Result |
|---|---|---|---|
| LangChain | Successful | Successful | Passed |
| Haystack | Successful | Successful | Passed |
| LlamaIndex | Successful | Successful | Passed |
| LlamaStack | Successful | Successful | Passed |

All four frameworks returned relevant document content for the test questions.

## 5. Observations

**LangChain:** Successfully loaded the document, split it into three chunks, generated embeddings and retrieved relevant results using FAISS.

**Haystack:** Successfully created an embedding-based retrieval pipeline using an in-memory document store.

**LlamaIndex:** Successfully created a vector index and retrieved relevant document sections using its retriever.

**LlamaStack:** Successfully uploaded the document to its vector store and retrieved relevant content through its API.

## 6. Limitations

- Full LLM-generated answers were not tested across all four frameworks.
- Autonomous agent execution was not completed across all four frameworks.
- Production-scale load and performance testing was not conducted.
- Retrieval scores from different providers were not treated as directly comparable.

## 7. Conclusion

All four frameworks successfully completed the practical retrieval tests.

The exercise demonstrated different approaches to document loading, embedding generation, vector storage and information retrieval.

The results provide a foundation for the final framework evaluation and recommendations.