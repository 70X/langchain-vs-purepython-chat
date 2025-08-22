from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline


def setup_local_model(model_name="microsoft/DialoGPT-small"):
    print("Setting up local model (this may take a moment to download)...")
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)

    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    pipe = pipeline(
        "text-generation",
        model=model,
        tokenizer=tokenizer,
        max_new_tokens=50,
        temperature=0.7,
        do_sample=True,
        pad_token_id=tokenizer.eos_token_id,
        return_full_text=False,
    )

    hf_pipeline = HuggingFacePipeline(pipeline=pipe)
    return ChatHuggingFace(llm=hf_pipeline)


def menu(model):
    llm = setup_local_model(model)
    system_prompt = (
        "You are a helpful AI assistant. Answer the following question: {input}"
    )
    conversation_prompt = ChatPromptTemplate.from_template(system_prompt)

    conversation_chain = conversation_prompt | llm | StrOutputParser()

    conversation_history = []
    print("\nAsk questions (type 'quit' to exit):")
    while True:
        question = input("\nYour question: ").strip()
        if question.lower() in ["quit", "exit", "q"]:
            break

        try:
            response = conversation_chain.invoke(
                {"input": question, "history": conversation_history}
            )
            conversation_history.extend(
                [HumanMessage(content=question), AIMessage(content=response)]
            )
            print(f"Assistant: {response}")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    menu("microsoft/DialoGPT-small")
