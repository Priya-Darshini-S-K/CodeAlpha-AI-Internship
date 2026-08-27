import streamlit as st
import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="FAQ AI Assistant",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================
st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.title {
    text-align: center;
    font-size: 38px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #888;
    font-size: 16px;
    margin-bottom: 30px;
}

.chat-container {
    max-width: 850px;
    margin: auto;
}

.user-label {
    font-weight: 600;
    margin-bottom: 5px;
}

.bot-label {
    font-weight: 600;
    margin-bottom: 5px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD FAQ DATA
# ==========================================
try:
    with open("faqs.json", "r", encoding="utf-8") as file:
        faqs = json.load(file)

except FileNotFoundError:
    st.error("faqs.json file not found.")
    st.stop()


questions = [faq["question"] for faq in faqs]
answers = [faq["answer"] for faq in faqs]


# ==========================================
# TEXT PREPROCESSING
# ==========================================
def preprocess_text(text):

    text = text.lower()

    text = re.sub(
        r"[^a-zA-Z0-9\s]",
        "",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    ).strip()

    return text


processed_questions = [
    preprocess_text(question)
    for question in questions
]


# ==========================================
# TF-IDF
# ==========================================
vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    stop_words="english"
)

question_vectors = vectorizer.fit_transform(
    processed_questions
)


# ==========================================
# FIND BEST ANSWER
# ==========================================
def get_answer(user_question):

    cleaned_question = preprocess_text(
        user_question
    )

    user_vector = vectorizer.transform(
        [cleaned_question]
    )

    similarity = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_index = similarity.argmax()

    best_score = similarity[0][best_index]

    # Confidence threshold
    if best_score < 0.15:

        return (
            "I'm sorry, I don't have enough information "
            "to answer that question. Please try asking "
            "about our services, account, support, payment, "
            "or working hours."
        )

    return answers[best_index]


# ==========================================
# SESSION CHAT HISTORY
# ==========================================
if "messages" not in st.session_state:

    st.session_state.messages = []


# ==========================================
# SIDEBAR
# ==========================================
with st.sidebar:

    st.title("🤖 FAQ AI")

    st.write(
        "Your AI-powered FAQ assistant"
    )

    st.markdown("---")

    st.subheader("💡 Try asking")

    st.write("• What are your working hours?")
    st.write("• How can I reset my password?")
    st.write("• How can I create an account?")
    st.write("• Do you provide technical support?")
    st.write("• What payment methods do you accept?")

    st.markdown("---")

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()


# ==========================================
# HEADER
# ==========================================
st.markdown(
    '<div class="title">🤖 FAQ AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask anything related to our services and support'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# DISPLAY CHAT HISTORY
# ==========================================
for message in st.session_state.messages:

    if message["role"] == "user":

        with st.chat_message(
            "user",
            avatar="👤"
        ):

            st.write(message["content"])

    else:

        with st.chat_message(
            "assistant",
            avatar="🤖"
        ):

            st.write(message["content"])


# ==========================================
# CHAT INPUT
# ==========================================
user_question = st.chat_input(
    "Message FAQ AI Assistant..."
)


# ==========================================
# PROCESS USER QUESTION
# ==========================================
if user_question:

    # Add user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    # Display user message
    with st.chat_message(
        "user",
        avatar="👤"
    ):

        st.write(user_question)


    # Generate answer
    answer = get_answer(
        user_question
    )


    # Add bot message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )


    # Display bot response
    with st.chat_message(
        "assistant",
        avatar="🤖"
    ):

        st.write(answer)