class ChatService:

    def ask(self, question: str):
        return {
            "answer": f"You asked: {question}"
        }