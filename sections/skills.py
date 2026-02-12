import streamlit as st

def show_skills():
    st.title("🛠️ Skills")

    col1, col2, col3= st.columns(3)

    with col1:
        st.subheader("1. Programming Languages")
        st.write("- Python\n- SQL")

        st.subheader("3. ML ,NLP & RAG")
        st.write("- Supervised & Unsupervised\n- Regression\n- TF-IDF\n- Text Preprocessing \n- Feature Engineering \n - Model Evaluation (Accuracy, Precision, Recall) ")

    with col2:
        st.subheader("2. Libraries & LLM")
        st.write("- Pandas\n- NumPy\n- Scikit-learn\n- Matplotlib\n- Langchain\n- OpenAI API")

        st.subheader("4. Tools")
        st.write("- Power BI \n- Streamlit\n- Git\n- MySQL \n- Jupyter Notebook")
        
    with col3:
        st.subheader("1. Advance EXCEL")
        st.write("- Vlookup\n- Xlookup")

        