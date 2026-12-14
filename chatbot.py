
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import knowledge


class Chatbot:

    def __init__(self):
        self.data = knowledge.load_knowledge()

        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            stop_words="english"
        )

        self.question_vectors = self.vectorizer.fit_transform(
            self.data["question"].astype(str)
        )

    def get_response(self, user_question):

        user_vector = self.vectorizer.transform(
            [user_question]
        )

        similarity = cosine_similarity(
            user_vector,
            self.question_vectors
        )

        best_match_index = similarity.argmax()
        confidence = similarity[0][best_match_index]

        if confidence < 0.18:
            return (
                "Sorry, I don't know the answer to this question.",
                float(confidence),
                None
            )

        answer = self.data.iloc[best_match_index]["answer"]
        matched_question = self.data.iloc[best_match_index]["question"]

        return (
            answer,
            float(confidence),
            matched_question
        )
