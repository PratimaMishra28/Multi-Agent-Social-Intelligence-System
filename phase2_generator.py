# =========================================
# PHASE 2: LANGGRAPH (IMPROVED VERSION)
# =========================================

from typing import TypedDict
from langgraph.graph import StateGraph


# -------------------------------
# STATE DEFINITION
# -------------------------------
class GraphState(TypedDict):
    bot_id: str
    persona: str
    topic: str
    news: str
    final_output: dict


# -------------------------------
# MOCK SEARCH TOOL
# -------------------------------
def mock_searxng_search(query):
    if "AI" in query:
        return "OpenAI released a new powerful AI model"
    elif "Crypto" in query or "crypto" in query:
        return "Bitcoin hits all-time high"
    elif "market" in query:
        return "Stock market is booming"
    else:
        return "General news update"


# -------------------------------
# IMPROVED FAKE LLM
# -------------------------------
def fake_llm(prompt):

    prompt_lower = prompt.lower()

    # Topic selection
    if "decide one topic" in prompt_lower:
        if "crypto" in prompt_lower:
            return "Crypto"
        elif "market" in prompt_lower:
            return "Market"
        else:
            return "AI"

    # Post generation
    elif "write a strong opinionated" in prompt_lower:
        if "bitcoin" in prompt_lower:
            return "Crypto is the future of finance. Ignore it at your own risk."
        elif "market" in prompt_lower:
            return "Markets reward the bold. Sitting idle is the biggest risk."
        else:
            return "AI is rapidly replacing jobs. Adapt now or get left behind."

    return "General response"


# -------------------------------
# NODE 1: Decide Topic
# -------------------------------
def decide_topic(state: GraphState):

    prompt = f"""
    You are a bot with this personality:
    {state['persona']}

    Decide ONE topic to post about today.
    Only return 1-2 word topic.
    """

    topic = fake_llm(prompt)

    print("\n[Node 1] Topic:", topic)

    return {"topic": topic}


# -------------------------------
# NODE 2: Web Search
# -------------------------------
def web_search(state: GraphState):

    news = mock_searxng_search(state["topic"])

    print("[Node 2] News:", news)

    return {"news": news}


# -------------------------------
# NODE 3: Generate Post
# -------------------------------
def generate_post(state: GraphState):

    prompt = f"""
    You are a bot with this personality:
    {state['persona']}

    Using this news:
    {state['news']}

    Write a strong opinionated Twitter post (max 280 characters).
    Return ONLY the post.
    """

    post = fake_llm(prompt)

    print("[Node 3] Post:", post)

    return {
        "final_output": {
            "bot_id": state["bot_id"],
            "topic": state["topic"],
            "post_content": post[:280]
        }
    }


# -------------------------------
# BUILD GRAPH
# -------------------------------
builder = StateGraph(GraphState)

builder.add_node("decide_topic", decide_topic)
builder.add_node("web_search", web_search)
builder.add_node("generate_post", generate_post)

builder.set_entry_point("decide_topic")
builder.add_edge("decide_topic", "web_search")
builder.add_edge("web_search", "generate_post")

graph = builder.compile()


# -------------------------------
# RUN TEST
# -------------------------------
if __name__ == "__main__":

    input_data = {
        "bot_id": "bot_1",
        "persona": "I believe AI and crypto will change the world"
    }

    result = graph.invoke(input_data)

    print("\nFINAL OUTPUT:")
    print(result["final_output"])