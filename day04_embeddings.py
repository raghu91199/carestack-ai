import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")  # small model, about 90 MB, downloads on first run

SENTENCES = [
    "Regular physical activity can help lower high blood pressure.",
    "Eating less salt is recommended for adults with hypertension.",
    "People with type 2 diabetes should have their blood glucose monitored regularly.",
    "Frequent urination, extreme thirst and tiredness can be signs of diabetes.",
    "Reliever inhalers are used to ease asthma symptoms quickly.",
    "Using a spacer can make an inhaler easier to use correctly.",
    "Washing hands with soap and water helps prevent the spread of infection.",
    "Healthcare staff should clean their hands before and after contact with a patient.",
    "Patients should bring a list of their current medicines to every appointment.",
    "The hospital car park is closed for maintenance on Sunday.",
]

QUERIES = [
    "How can I bring my blood pressure down?",
    "I feel exhausted and keep needing to drink water",   # shares almost no words with its best match
    "How do I stop germs spreading on the ward?",
    "What is the capital of France?",                      # unrelated on purpose
    "ब्लड प्रेशर कैसे कम करें",
]


def cosine_similarity(a, b):
    """cos(angle) = (a . b) / (|a| * |b|), written by hand."""
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def top_k(query, embeddings, k=3):
    q = model.encode(query)
    scores = [cosine_similarity(q, e) for e in embeddings]
    ranked = sorted(zip(scores, SENTENCES), reverse=True)
    return ranked[:k]


if __name__ == "__main__":
    embeddings = model.encode(SENTENCES)
    print("embeddings shape:", embeddings.shape)
    print("max input length of this model:", model.max_seq_length)
    print("first 8 numbers of sentence 1:", np.round(embeddings[0][:8], 3))
    print("sanity check, a vector vs itself:", round(cosine_similarity(embeddings[0], embeddings[0]), 3))

    for query in QUERIES:
        print(f"\nQUERY: {query}")
        for score, sentence in top_k(query, embeddings):
            print(f"  {score:.3f}  {sentence}")
