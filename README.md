# LangChain vs Pure Python Chat

This project is an experimental playground to compare **LangChain-based** and **pure Python-based** approaches for building conversational AI with Hugging Face models.

You can run the same chat logic using:

- **LangChain framework** (`chat/langchain.py`)
- **Pure Python implementation** (`chat/pure_python.py`)

## 🛠️ Prerequisites

Before running the project, make sure you have the following installed:

- **Docker**  - [Get Docker](https://www.docker.com/get-started)

- **CMake**  - [Get CMake](https://cmake.org/download/)

## 🛠️ Installation

```sh
make build
```

## 🚀 Run

```sh
make dev
```

## 🤖 Models

By default, the project runs with `microsoft/DialoGPT-small` for testing purposes.

Other models you could try:

- microsoft/DialoGPT-medium
- gpt2
- distilgpt2

⚠️ Note: Switching models may require small code changes in chat/langchain.py or chat/pure_python.py (e.g., adjusting tokenizer/model class).

## Example

With Lang Chain Framework type '1':

```sh
Choose option:
1. Lang Chain Framework
2. Pure Python
Enter 1 or 2: 1
Setting up local model (this may take a moment to download)...
tokenizer_config.json: 100%|█████████████████████████████████████████████████| 614/614 [00:00<00:00, 2.45MB/s]
vocab.json: 1.04MB [00:00, 24.8MB/s]
merges.txt: 456kB [00:00, 58.8MB/s]
config.json: 100%|███████████████████████████████████████████████████████████| 641/641 [00:00<00:00, 3.86MB/s]
model.safetensors: 100%|███████████████████████████████████████████████████| 351M/351M [00:07<00:00, 47.5MB/s]
generation_config.json: 100%|█████████████████████████████████████████████████| 124/124 [00:00<00:00, 843kB/s]
Device set to use cpu

Ask questions (type 'quit' to exit):

Your question: are you there?
Assistant: Are you talking to yourself?

Your question: quit
```

With pure python-based type '2':

```sh
Choose option:
1. Lang Chain Framework
2. Pure Python
Enter 1 or 2: 2
tokenizer_config.json: 100%|█████████████████████████████████████████████████| 614/614 [00:00<00:00, 3.17MB/s]
vocab.json: 1.04MB [00:00, 26.3MB/s]
merges.txt: 456kB [00:00, 23.1MB/s]
config.json: 100%|███████████████████████████████████████████████████████████| 641/641 [00:00<00:00, 3.74MB/s]
model.safetensors: 100%|███████████████████████████████████████████████████| 351M/351M [00:07<00:00, 48.1MB/s]
generation_config.json: 100%|█████████████████████████████████████████████████| 124/124 [00:00<00:00, 848kB/s]

Ask questions (type 'quit' to exit):

Your question: are you there?
Assistant: I can help you.

Your question: quit
```
