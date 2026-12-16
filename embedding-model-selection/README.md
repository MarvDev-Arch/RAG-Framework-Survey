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