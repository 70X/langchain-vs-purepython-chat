# LangChain vs Pure Python Chat

This project is an experimental playground to compare **LangChain-based** and **pure Python-based** approaches for building conversational AI with Hugging Face models.

You can run the same chat logic using:

- **LangChain framework** (`chat/langchain.py`)
- **Pure Python implementation** (`chat/pure_python.py`)


## 🛠️ Installation

```sh
make build
```

## 🚀 Run

```sh
make run
```

## 🤖 Models

By default, the project runs with `microsoft/DialoGPT-small` for testing purposes.

Other models you could try:

- microsoft/DialoGPT-medium
- gpt2
- distilgpt2

⚠️ Note: Switching models may require small code changes in chat/langchain.py or chat/pure_python.py (e.g., adjusting tokenizer/model class).
