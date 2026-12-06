from dotenv import load_dotenv
from google import genai
from src.retriever import retrieve_reranked

load_dotenv()  # Reads GEMINI_API_KEY from your .env file
client = genai.Client()
def ans_q (query ,k=3):
    chunks=retrieve_reranked(query,k=k)
    context=""
    for item in (chunks):
        context+="[Source: " + item["source"] + "]\n" + item["text"] + "\n\n"
    system_instruction = """You are the Shyama Institute of Technology (SIT) rulebook assistant.
        Answer ONLY using the provided Context.
        Always cite the source filename like [Source: filename.txt].
        If the answer is not in the Context, say: I cannot find this in the SIT rulebooks.
    """
    interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    system_instruction=system_instruction,
    input=f"Context:\n{context}\n\nQuestion: {query}",
)
    return interaction.output_text
if __name__ == "__main__":
    for q in [
        "What is the curfew timing for Block A hostel?",
        "What is the minimum attendance required for theory courses?",
    ]:
        print("Q:", q)
        print("A:", ans_q(q), "\n")