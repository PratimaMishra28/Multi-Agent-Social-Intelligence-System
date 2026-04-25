# ===============================
# PHASE 1: PERSONA MATCHING ROUTER
# ===============================

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


# -------------------------------
# STEP 1: Create Embedding Model
# -------------------------------
def create_embedding_model():
    return HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )


# -------------------------------
# STEP 2: Define Bot Personas
# -------------------------------
bot_personas = {
    "bot_1": "I believe AI and crypto will solve all human problems. I love Elon Musk and technology.",
    "bot_2": "I believe technology and capitalism are destroying society. I care about privacy and nature.",
    "bot_3": "I care only about markets, trading, ROI, and making money."
}


# -------------------------------
# STEP 3: Create Vector DB
# -------------------------------
def create_vector_db():
    embedding_model = create_embedding_model()

    texts = list(bot_personas.values())
    ids = list(bot_personas.keys())

    return FAISS.from_texts(texts, embedding_model, metadatas=[{"id": i} for i in ids])


vector_db = create_vector_db()


# -------------------------------
# STEP 4: Routing Function
# -------------------------------
def route_post_to_bots(post_content, threshold=1.5):
    """
    Returns matched bot IDs based on similarity
    """

    results = vector_db.similarity_search_with_score(post_content)

    matched_bots = []

    print("\n--- DEBUG SCORES ---")

    for doc, score in results:
        bot_id = doc.metadata["id"]

        print(bot_id, "→", doc.page_content, "| Score:", score)

        if score < threshold:
            matched_bots.append(bot_id)

    return matched_bots


# -------------------------------
# STEP 5: Test
# -------------------------------
if __name__ == "__main__":

    post = "OpenAI released a powerful new AI model"

    matched = route_post_to_bots(post)

    print("\n--- MATCHED BOTS ---")

    for bot in matched:
        print("-", bot)