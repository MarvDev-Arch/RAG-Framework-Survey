\# Day 5: RAG Framework Comparison Matrix



\*\*Project:\*\* RAG Framework Survey  

\*\*Date:\*\* 30 November 2026  

\*\*Author:\*\* Ifeanyi Marvelous Akpati



\## 1. Framework Comparison



| Feature | LangChain | Haystack | LlamaIndex | LlamaStack |

|---|---|---|---|---|

| Document loading | TextLoader | Document components | SimpleDirectoryReader | Files API |

| Text processing | RecursiveCharacterTextSplitter | Pipeline components | Document processing | API-based workflow |

| Embedding model | HuggingFaceEmbeddings | Sentence Transformers | HuggingFaceEmbedding | Sentence Transformers provider |

| Vector storage | FAISS | InMemoryDocumentStore | VectorStoreIndex | FAISS |

| Retrieval | Similarity search | InMemoryEmbeddingRetriever | Index retriever | Vector Stores Search API |

| Practical retrieval test | Successful | Successful | Successful | Successful |

| Agent and tool support | Tool integration tested separately | Pipeline component integration | Query and agent capabilities | API and tool capabilities |

| Observability | Integrations available | Pipeline monitoring and tracing integrations | Instrumentation available | API and telemetry capabilities |



\## 2. Practical Testing Results



All four frameworks were tested using:



\- Shared document: `corpus/rag-introduction.txt`

\- Test questions: `corpus/test-questions.txt`

\- Embedding model: `all-MiniLM-L6-v2`



| Framework | Document Loading | Retrieval Test | Overall Result |

|---|---|---|---|

| LangChain | Successful | Successful | Passed |

| Haystack | Successful | Successful | Passed |

| LlamaIndex | Successful | Successful | Passed |

| LlamaStack | Successful | Successful | Passed |



\## 3. Strengths and Limitations



\### LangChain

\*\*Strengths\*\*

\- Supports integrations with different LLM providers and tools.

\- Provides flexible application development components.

\- Supports vector stores such as FAISS.



\*\*Limitations\*\*

\- Requires careful management of integrations and dependencies.

\- Some advanced features require external API credentials.



\### Haystack

\*\*Strengths\*\*

\- Provides a structured pipeline approach.

\- Supports modular document processing and retrieval.

\- Offers components that can be connected into workflows.



\*\*Limitations\*\*

\- Requires familiarity with its component and pipeline structure.

\- Additional integrations may require separate packages.



\### LlamaIndex

\*\*Strengths\*\*

\- Focuses on connecting data sources to LLM applications.

\- Provides convenient document loading and indexing.

\- Offers different retrieval and indexing strategies.



\*\*Limitations\*\*

\- Advanced workflows may require additional integrations.

\- Complex indexing configurations require further understanding.



\### LlamaStack

\*\*Strengths\*\*

\- Provides standardized APIs for AI application development.

\- Supports configurable providers and services.

\- Provides API-based file and vector-store operations.



\*\*Limitations\*\*

\- Requires server and provider configuration.

\- Some advanced operations depend on supported providers and API configuration.



\## 4. Important Testing Limitations



The practical work completed in this project focused mainly on document retrieval.



The following were not fully evaluated:



\- Full LLM answer generation across all four frameworks.

\- Autonomous agent execution across all four frameworks.

\- Production-scale performance and load testing.

\- A complete observability comparison using live monitoring data.



LangChain's calculator tool was tested independently, but this does not establish successful autonomous agent execution.



\## 5. Conclusion



All four frameworks successfully completed the practical document retrieval tests using the shared document and embedding model.



The frameworks provide different approaches to document ingestion, indexing, vector storage and retrieval.



LangChain offers flexible integrations, Haystack provides structured pipelines, LlamaIndex focuses on data indexing and retrieval, while LlamaStack provides standardized APIs and configurable services.



Further evaluation of answer generation, agent execution, observability and production performance is required before making a final production recommendation.

