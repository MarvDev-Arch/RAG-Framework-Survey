# Day 5: Testing and Framework Comparison

**Project:** RAG Framework Survey  
**Author:** Ifeanyi Marvelous Akpati  
**Date:** 30 November 2026  
**Status:** Completed

## 1. Introduction

Day 5 focused on reviewing and comparing four RAG frameworks: LangChain, Haystack, LlamaIndex and LlamaStack.

The comparison was based on the practical implementations completed on Day 4, focusing on document ingestion, embeddings, vector storage, retrieval, tools and production capabilities.

## 2. Framework Comparison

### LangChain
- Document loading: TextLoader.
- Text splitting: RecursiveCharacterTextSplitter.
- Embeddings: HuggingFaceEmbeddings.
- Vector storage: FAISS.
- Retrieval: Similarity search.
- Tool integration: Calculator tool tested independently.

### Haystack
- Document loading: Haystack Document components.
- Embeddings: Sentence Transformers.
- Vector storage: InMemoryDocumentStore.
- Retrieval: InMemoryEmbeddingRetriever.
- Workflow: Connected pipeline components.

### LlamaIndex
- Document loading: SimpleDirectoryReader.
- Embeddings: HuggingFaceEmbedding.
- Indexing: VectorStoreIndex.
- Retrieval: Index retriever.

### LlamaStack
- Document upload: Files API.
- Embeddings: Sentence Transformers provider.
- Vector storage: FAISS.
- Retrieval: Vector Stores Search API.
- Configuration: Starter distribution and API server.

## 3. Practical Testing Summary

All four frameworks were tested using:

- Shared document: rag-introduction.txt.
- Common questions: test-questions.txt.
- Embedding model: all-MiniLM-L6-v2.

| Framework | Retrieval Test | Result |
|---|---|---|
| LangChain | Successful | Passed |
| Haystack | Successful | Passed |
| LlamaIndex | Successful | Passed |
| LlamaStack | Successful | Passed |

All four frameworks successfully retrieved relevant document content.

## 4. Strengths and Limitations

| Framework | Strengths | Limitations |
|---|---|---|
| LangChain | Flexible integrations and tool support | Requires management of multiple integrations |
| Haystack | Structured and modular pipelines | Requires understanding of pipeline components |
| LlamaIndex | Strong document indexing and retrieval capabilities | Advanced workflows may require additional integrations |
| LlamaStack | Standardized APIs and configurable services | Requires server and provider configuration |

## 5. Agents and Tool Integration

LangChain provides tool integration capabilities. A calculator tool was tested independently and returned the expected result.

Haystack supports modular pipeline components and integrations.

LlamaIndex provides query and agent capabilities through its framework ecosystem.

LlamaStack provides APIs and configurable services for AI application development.

Full autonomous agent execution was not tested across all four frameworks.

## 6. Observability and Production Readiness

The frameworks provide different approaches to monitoring, debugging and production deployment.

However, this project did not include a complete live observability implementation, production deployment or load testing.

Further practical testing would be required to establish their performance under production workloads.

## 7. Challenges and Lessons Learned

During the project, I worked through package installation issues, import errors, document path problems and framework configuration.

I learned how different frameworks manage document ingestion, embedding generation, vector storage and retrieval.

I also gained a better understanding of the differences between component-based pipelines, indexing systems and API-based AI services.

## 8. Screenshot Evidence

Practical screenshots are stored in:

`diagrams/day5/`

The folder contains evidence of:
- Project structure.
- LangChain implementation.
- Haystack implementation.
- LlamaIndex implementation.
- LlamaStack implementation.
- Testing results documentation.

## 9. Conclusion

Day 5 provided a practical comparison of four RAG frameworks.

All four frameworks successfully completed the document retrieval tests using the shared document and embedding model.

The comparison showed that each framework has a different approach to building RAG applications.

The findings will support the final report, framework selection guide and technical recommendations on Day 6.