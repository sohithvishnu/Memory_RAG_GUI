from agents import Agent, simulate_conversation
from summarizer import summarize_text
from utils import save_conversation_log

def run_test():
    traveler_prompt = (
        "You are a traveler planning a trip to German-speaking Switzerland. "
        "You are curious about must-visit places, culture, and travel tips."
    )
    assistant_prompt = (
        "You are a helpful and friendly travel assistant AI. "
        "You provide detailed recommendations and ask clarifying questions."
    )

    traveler = Agent("Traveler", traveler_prompt)
    assistant = Agent("Assistant", assistant_prompt)

    convo_log = simulate_conversation(traveler, assistant, turns=4)

    convo_text = "\n".join([f"{speaker}: {msg}" for speaker, msg in convo_log])
    summary = summarize_text(convo_text)

    print("\n=== Conversation Summary ===\n")
    print(summary)

    save_conversation_log(convo_log)

if __name__ == "__main__":
    run_test()
