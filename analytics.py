import pandas as pd
import plotly.express as px
import database
import streamlit as st

def show_analytics():

    st.title("📊 Data Analytics Dashboard")

    rows = database.get_messages()

    if not rows:
        st.warning("No Data Available Yet")
        return

    columns = [
        "id",
        "session_id",
        "role",
        "message",
        "confidence",
        "matched_question",
        "created_at"
    ]

    df = pd.DataFrame(rows, columns=columns)

    user_df = df[df["role"] == "user"]

    total_questions = len(user_df)
    total_messages = len(df)
    total_users = df["session_id"].nunique()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Questions", total_questions)
    col2.metric("Total Messages", total_messages)
    col3.metric("Total Sessions", total_users)

    st.divider()

    st.subheader("🔥 Most Popular Questions")

    if total_questions > 0:

        popular = user_df["message"].value_counts().head(10)

        fig = px.bar(
            x=popular.index,
            y=popular.values,
            title="Most Asked Questions",
            labels={
                "x": "Questions",
                "y": "Number of Times Asked"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("💬 Recent Chat History")

    st.dataframe(
        df[["role", "message", "created_at"]],
        use_container_width=True
    )