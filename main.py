from src.rag_pipeline import build_rag_pipeline, generate_answer

def main():
    vectorstore = build_rag_pipeline(
    r"C:\Users\user\Documents\innomatics lab\RAG_Project\RAG Project\rag-project\data\ml_notes.pdf")

    while True:
        query = input("\nAsk a question (or type 'exit'): ")

        if query.lower() == "exit":
            break

        answer = generate_answer(vectorstore, query)
        print("\nAnswer:\n", answer)

 
if __name__ == "__main__":
    main()