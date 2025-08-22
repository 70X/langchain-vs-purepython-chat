from chat.langchain import menu as lc_menu
from chat.pure_python import menu as py_menu


def main():
    model = "microsoft/DialoGPT-small"
    # Alternative models you can try:
    # "microsoft/DialoGPT-medium" - Small, fast model good for chat
    # "microsoft/DialoGPT-small" - Even smaller/faster
    # "gpt2" - Classic GPT-2, very fast
    # "distilgpt2" - Distilled version of GPT-2, good balance

    print("Choose option:")
    print("1. Lang Chain Framework")
    print("2. Pure Python")

    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        lc_menu(model)
    elif choice == "2":
        py_menu(model)
    else:
        print("Invalid choice, using local model...")
        return main()


if __name__ == "__main__":
    main()
