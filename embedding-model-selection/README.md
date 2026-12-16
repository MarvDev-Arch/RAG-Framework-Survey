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

<img width="1917" height="1077" alt="embedding-model-selection_screenshots_day1_project_structure" src="https://github.com/user-attachments/assets/45e2f452-77b1-434c-8ff0-36970ee697f0" />
embedding-model-selection_screenshots_day1_project_structure

<img width="1572" height="718" alt="python -m pip install numpy pandas scikit" src="https://github.com/user-attachments/assets/dfa127cd-54d0-4c07-91fd-429ef3e4819a" />

python -m pip install numpy pandas scikit
<img width="1572" height="722" alt="python -m pip install sentence-transformers" src="https://github.com/user-attachments/assets/3b9cb490-0650-41c2-89ca-3d374a9461a7" />
python -m pip install sentence-transformers

<img width="1916" height="1077" alt="screenshots_day1_bge-embedding-results" src="https://github.com/user-attachments/assets/5e5df3c4-b4ee-408b-a19b-e623ea82044d" />
screenshots_day1_bge-embedding-results

<img width="1917" height="1077" alt="screenshots_day1_dependencies-installed" src="https://github.com/user-attachments/assets/e4517e6a-f95d-4c68-83ce-43e3365f929d" />
screenshots_day1_dependencies-installed

<img width="1567" height="720" alt="transformers" src="https://github.com/user-attachments/assets/413429ee-8461-48ad-923e-ea4dfa442c58" />

transformers




## Conclusion

Day 1 provided practical experience with embedding models. I successfully loaded BGE-small-en-v1.5, converted sample sentences into vectors and compared their semantic similarity.

This provides the foundation for researching and benchmarking BGE, E5, Cohere, OpenAI, Voyage and Jina embedding models.
