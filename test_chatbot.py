
from chatbot import Chatbot

bot = Chatbot()

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    answer, confidence, matched_question = bot.get_response(question)

    print("Chatbot:", answer)
    print("Confidence:", round(confidence, 2))
    print("Matched Question:", matched_question)

    print("-------------------------")
