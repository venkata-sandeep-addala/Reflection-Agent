# 🐦 Twitter Tweet Reflection Agent (LangGraph + LLM)

An intelligent **self-improving tweet generation agent** built using **LangGraph** and **LangChain**.
This agent iteratively generates, critiques, and refines tweets to improve **virality, clarity, and engagement**.

---

## 🚀 Overview

This project demonstrates a **reflection-based agent loop**:

1. Generate a tweet
2. Critique the tweet
3. Improve the tweet based on feedback
4. Repeat until stopping condition

It mimics how a human content creator iterates on ideas — but powered by LLMs.

---

## 🧠 Architecture

The agent is implemented using **LangGraph** with a shared state:

```
Generate → Reflect → Generate → Reflect → ... → END
```

### Key Components

* **State**: Shared message history (`MessagesState`)
* **Generation Node**: Produces tweet
* **Reflection Node**: Critiques tweet
* **Loop Control**: Stops after a fixed number of iterations

---

## 🏗️ Tech Stack

* **LangGraph** – Workflow orchestration
* **LangChain** – Prompt + chaining
* **Groq LLM (LLaMA 3.3 70B)** – Fast inference
* **Python** – Core implementation

---

## 📂 Project Structure

```
.
├── main.py              # LangGraph workflow
├── chains.py           # Prompt + LLM chains
├── .env                # API keys
├── graph.png           # Graph visualization
└── README.md
```

---

## ⚙️ How It Works

### 1. Shared State

The agent maintains a growing conversation:

```python
{
    "messages": [HumanMessage, AIMessage, ...]
}
```

---

### 2. Generation Step

* Takes full message history
* Generates an improved tweet

Prompt role:

> "You are a twitter tech influencer assistant..."

---

### 3. Reflection Step

* Reviews generated tweet
* Provides critique and recommendations

Prompt role:

> "You are a viral twitter influencer grading a tweet..."

---

### 4. Iterative Improvement

Each loop:

* Appends new messages
* Feeds full context back into LLM
* Produces better output

---

### 5. Stopping Condition

The loop stops when:

```python
len(messages) > 6
```

---

## 🔄 Execution Flow

1. User provides initial tweet
2. Model generates improved tweet
3. Model critiques its own output
4. Feedback is treated as user input
5. Model improves again
6. Final tweet returned

---


---

## 🧩 Key Concepts

### 🔹 MessagesPlaceholder

Injects full conversation history into prompts.

### 🔹 Annotated + add_messages

Ensures messages are **appended** instead of overwritten.

### 🔹 Reflection Pattern

A powerful agent design:

* Generate → Evaluate → Improve

---

## 💡 Why This Matters

This project demonstrates:

* Self-improving AI systems
* Iterative reasoning loops
* Prompt engineering with memory
* Agent design patterns (Reflection / Self-Critique)

---

## ▶️ How to Run

### 1. Install dependencies

```terminal
uv init
uv add langchain langgraph langchain-community langchain-groq python-dotenv black isort
```

---

### 2. Set environment variables

Create `.env`:

```
GROQ_API_KEY=your_api_key
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=your_end_point
LANGSMITH_API_KEY=your_api_key
LANGSMITH_PROJECT=your_project_name
```

---

### 3. Run the project

```bash
python main.py
```

---

## 📊 Graph Visualization

The workflow graph is saved as:

```
graph.png
```

It visually represents the agent loop.

---

## 🔥 Future Enhancements

* Add **tweet scoring metrics**
* Integrate **RAG for trending topics**
* Add **multi-agent collaboration**
* Stream outputs in real-time
* Deploy as an API or web app

---

## 🤝 Contribution

Feel free to fork, improve, and experiment with new agent patterns.

---

## 📜 License

MIT License

---

## 🙌 Acknowledgements

* LangChain & LangGraph ecosystem
* Groq for ultra-fast LLM inference

---

## ⭐ Final Thought

This project is a simple but powerful demonstration of:

> **"LLMs that improve themselves through feedback loops."**
