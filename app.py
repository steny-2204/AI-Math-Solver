
import streamlit as st
import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Configure application
st.set_page_config(
    page_title="AI Math Solver",
    page_icon="🧮",
    layout="centered"
)


st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #172554);
    color: white;
}

/* Main Heading */
h1 {
    color: #60a5fa;
    text-align: center;
    font-size: 42px;
    font-weight: bold;
}

/* Subheadings */
h2, h3 {
    color: #93c5fd;
}

/* Text Input */
.stTextArea textarea {
    background-color: #1e293b;
    color: white;
    border: 1px solid #3b82f6;
    border-radius: 12px;
    font-size: 16px;
}

/* Buttons */
.stButton button {
    background: linear-gradient(90deg, #2563eb, #9333ea);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: bold;
    width: 100%;
    transition: 0.3s;
}

/* Button Hover */
.stButton button:hover {
    background: linear-gradient(90deg, #1d4ed8, #7e22ce);
    color: white;
    border: 1px solid #60a5fa;
}

/* Solution Cards */
.stAlert {
    border-radius: 12px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111827;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# Application heading
st.title("🧮 AI Math Solver")
st.subheader("Generative AI Powered Mathematics Application")

st.write(
    "Welcome! Enter your mathematical problem "
    "and let AI solve it with step-by-step explanations."
)

# Initialize Gemini model and chain
@st.cache_resource
def create_math_chain():

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0
    )

    # Prompt template
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are an expert mathematics tutor.

            Solve the user's mathematical questions accurately.

            Follow this structure:

            1. Problem identification
            2. Mathematical concept
            3. Step-by-step calculation
            4. Final answer
            5. Answer verification

            Use simple language and explain every step.
            Format mathematical equations clearly.
            """
        ),
        ("human", "{question}")
    ])

    # Output parser
    parser = StrOutputParser()

    # Build LangChain
    chain = prompt | llm | parser

    return chain


# User input section
st.markdown("---")
st.header("Enter Your Math Problem")

question = st.text_area(
    "Mathematical Question",
    placeholder="Example: Solve 2x + 5 = 15",
    height=120
)

# Solve button
if st.button("✨ Solve with AI", use_container_width=True):

    if not os.getenv("GOOGLE_API_KEY"):
        st.error("API key not found. Check your .env file.")

    elif not question.strip():
        st.warning("Please enter a mathematical question.")

    else:
        try:
            with st.spinner("AI is calculating your answer..."):

                math_chain = create_math_chain()

                answer = math_chain.invoke({
                    "question": question
                })

            st.success("Solution generated successfully!")

            st.markdown("## 📝 Step-by-Step Solution")

            st.markdown(answer)

        except Exception as e:
            st.error("Something went wrong!")
            st.write(str(e))


# Footer
st.markdown("---")
st.caption("Powered by Python | LangChain | Google Gemini AI")
