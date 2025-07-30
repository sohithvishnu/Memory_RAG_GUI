import requests

API_URL = "http://localhost:8000/chat"

class Agent:
    def __init__(self, name, persona_prompt):
        self.name = name
        self.persona_prompt = persona_prompt
        self.history = []

    def generate_message(self, incoming_message=None):
        history_for_api = []
        for turn in self.history[-5:]:
            history_for_api.append({"user": turn["user"], "assistant": turn["assistant"]})

        user_input = incoming_message if incoming_message else "Hello!"

        prompt_message = f"[Persona]\n{self.persona_prompt}\n\n{user_input}"

        payload = {"message": prompt_message, "history": history_for_api}
        response = requests.post(API_URL, json=payload)
        if response.status_code == 200:
            data = response.json()
            assistant_reply = data["response"]
            self.history.append({"user": user_input, "assistant": assistant_reply})
            return assistant_reply
        else:
            raise Exception(f"API error: {response.status_code} {response.text}")

def simulate_conversation(agent1, agent2, turns=6):
    print(f"Simulating conversation: {agent1.name} <-> {agent2.name}")
    incoming_message = None
    convo_log = []
    for _ in range(turns):
        msg1 = agent1.generate_message(incoming_message)
        convo_log.append((agent1.name, msg1))
        print(f"{agent1.name}: {msg1}")

        msg2 = agent2.generate_message(msg1)
        convo_log.append((agent2.name, msg2))
        print(f"{agent2.name}: {msg2}")

        incoming_message = msg2
    return convo_log
