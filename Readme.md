# 🧠 Evolving Persona Memory for Conversational AI

A lightweight, explainable memory framework that enables conversational agents to build, update, and recall an evolving understanding of users over time.

Inspired by long-term memory in humans and narrative profiles, this system tracks user facts, preferences, and traits as structured entries — with timestamps, sources, and semantic meaning — forming a dynamic "persona file."

---

## 🔍 Overview

This project implements a transparent memory module that:

- Summarizes and stores key information from each session
- Tracks how user facts evolve over time
- Enables retrieval of relevant information based on queries
- Cites the source and timestamp of memories during responses

Unlike traditional vector memory or session-only history, this design focuses on **temporal and explainable recall**.

---

## 📂 Features

- ✅ Structured JSON or database memory per user
- ✅ Timestamped entries with semantic embeddings
- ✅ Topic-based summarization and change tracking
- ✅ Lightweight retrieval system (no external RAG required)
- ✅ Pluggable into any LLM assistant or agent system

---

## 🧱 Memory Entry Structure

```json
{
  "topic": "travel_plan",
  "summary": "User planned a trip to Japan in September.",
  "timestamp": "2025-07-19T14:05:33",
  "source": "conversation_2025-07-19.txt",
  "confidence": "high",
  "embedding": [ ... ]
}
```

---

## 📌 Use Cases

- Personal assistants that adapt over time
- Coaching bots or wellness agents with evolving context
- Customer support with long-term client memory
- Educational agents with student learning history

---

## 🚀 Getting Started

```bash
# Clone the repository
git clone https://github.com/yourname/persona-memory-ai.git
cd persona-memory-ai

# Install requirements
pip install -r requirements.txt
```

> The system is modular. You can integrate it with any assistant pipeline (Ollama, OpenAI, local models, etc.)

---

## 🧠 Architecture

```
Conversation → Summarizer → Memory Tracker → Memory Store
                                 ↓
Query → Retriever → Memory Context → LLM Response Generator
```

- **Summarizer**: Extracts relevant persona facts from conversation.
- **Memory Tracker**: Compares new vs. old memory for updates.
- **Memory Store**: Timeline of memory entries with topics and timestamps.
- **Retriever**: Selects memory relevant to a new query.
- **Injector**: Adds memory context into LLM prompts.

---

## 📄 Research Paper

A detailed technical overview is available in the [paper](./persona_memory_ai.tex), which covers:

- Background and motivation
- Related work
- Architecture design
- Use cases and future directions

---

## 📈 Roadmap

- [ ] GUI for visualizing and editing persona memory
- [ ] Improved contradiction detection via NLI
- [ ] Embedding compression + search optimization
- [ ] Memory prioritization and decay strategies

---

## 🤝 Contributing

Pull requests, ideas, and collaborations are welcome. Please open an issue or start a discussion if you'd like to help!

---

## 📜 License

This project is open-sourced under the MIT License.

---

## 💡 Inspiration

This system draws from cognitive science, AI memory research, and the desire to make assistant systems more *aware*, *contextual*, and *human-aligned* over time.

```
