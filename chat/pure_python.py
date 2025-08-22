import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


def setup_local_model(model_name):
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)

    tokenizer.pad_token = tokenizer.eos_token
    return tokenizer, model


def menu(model):
    tokenizer, model = setup_local_model(model)

    conversation_history = None
    print("\nAsk questions (type 'quit' to exit):")
    while True:
        question = input("\nYour question: ").strip()
        if question.lower() in ["quit", "exit", "q"]:
            break

        if conversation_history is None:
            full_input = "You are a helpful AI assistant. " + question
        else:
            full_input = question

        new_user_input_ids = tokenizer.encode(
            full_input + tokenizer.eos_token, return_tensors="pt"
        )
        # Append to chat history
        if conversation_history is not None:
            bot_input_ids = torch.cat(
                [conversation_history, new_user_input_ids], dim=-1
            )
        else:
            bot_input_ids = new_user_input_ids

        try:
            # Generate response
            attention_mask = (bot_input_ids != tokenizer.pad_token_id).long()
            with torch.no_grad():
                chat_history_ids = model.generate(
                    bot_input_ids,
                    attention_mask=attention_mask,
                    max_length=1000,
                    num_beams=5,
                    no_repeat_ngram_size=3,
                    do_sample=True,
                    top_k=50,
                    top_p=0.95,
                    temperature=0.7,
                    pad_token_id=tokenizer.eos_token_id,
                )
            # Decode and print the response
            response = tokenizer.decode(
                chat_history_ids[:, bot_input_ids.shape[-1] :][0],
                skip_special_tokens=True,
            )
            print(f"Assistant: {response}")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    menu("microsoft/DialoGPT-small")
