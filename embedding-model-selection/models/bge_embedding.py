from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load BGE embedding model
print("Loading BGE model...")

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

sentences = [
    "Kubernetes manages containerized applications.",
    "Kubernetes helps deploy and manage containers.",
    "Python is a programming language.",
    "Docker packages applications into containers."
]

# Convert sentences into numerical vectors
embeddings = model.encode(sentences)

print("\nEMBEDDING RESULTS")
print("-----------------")
print("Model: BAAI/bge-small-en-v1.5")
print("Number of sentences:", len(sentences))
print("Vector dimensions:", embeddings.shape[1])

# Calculate similarity
similarities = cosine_similarity(embeddings)

print("\nSENTENCE SIMILARITY")
print("-------------------")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        print(
            f"Sentence {i + 1} vs Sentence {j + 1}: "
            f"{similarities[i][j]:.4f}"
        )

print("\nExperiment completed successfully!")