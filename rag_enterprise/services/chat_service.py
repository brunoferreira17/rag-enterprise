class ChatService:

    @staticmethod
    def ask(question: str):
        return {
            "answer": f"You asked: {question}"
        }