
import pandas as pd
import os

FILE_PATH = "data/knowledge_base.csv"


def create_knowledge_base():
    os.makedirs("data", exist_ok=True)

    if not os.path.exists(FILE_PATH):

        data = {
            "question": [
                "What is Python?",
                "What is Artificial Intelligence?",
                "What is Data Analytics?",
                "What is Machine Learning?",
                "What is SQL?"
            ],

            "answer": [
                "Python is a popular programming language.",
                "Artificial Intelligence is the ability of machines to perform tasks that normally require human intelligence.",
                "Data Analytics is the process of examining data to find useful information.",
                "Machine Learning is a branch of AI that allows computers to learn from data.",
                "SQL is a language used to manage and query databases."
            ]
        }

        df = pd.DataFrame(data)
        df.to_csv(FILE_PATH, index=False)


def load_knowledge():
    create_knowledge_base()
    return pd.read_csv(FILE_PATH)


def add_knowledge(question, answer):
    create_knowledge_base()

    df = pd.read_csv(FILE_PATH)

    new_data = pd.DataFrame([{
        "question": question,
        "answer": answer
    }])

    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(FILE_PATH, index=False)
