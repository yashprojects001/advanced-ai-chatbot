from fastapi import FastAPI
from app.llm import get_llm_response
from app.memory import ConversationMemory
from app.long_memory import LongTermMemory

app = FastAPI(title="Advanced AI Chatbot")

short_memory = ConversationMemory(max_messages=6)
long_memory = LongTermMemory()

@app.get("/")
def root():
    return {"status": "AI chatbot with long-term memory running"}

@app.post("/chat")
def chat(user_input: str):
    # Add user message to short-term memory
    short_memory.add_user_message(user_input)

    # Retrieve relevant long-term memory
    past_memories = long_memory.query_memory(user_input)

    # Combine memories
    combined_context = []
    for mem in past_memories:
        combined_context.append(
            {"role": "system", "content": f"Past memory: {mem}"}
        )

    combined_context.extend(short_memory.get_history())

    # Get AI response
    reply = get_llm_response(combined_context)

    # Store AI reply in short-term memory
    short_memory.add_ai_message(reply)

    # Decide what to store long-term (simple rule)
    if len(user_input.split()) > 4:
        long_memory.add_memory(user_input)

    return {"response": reply}
