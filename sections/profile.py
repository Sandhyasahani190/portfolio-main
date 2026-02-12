import streamlit as st

def show_Profile():
    st.title("👋 Hi, I'm Sandhya Sahani")

    st.subheader("Data Analyst | Data Science | Machine Learning & NLP")

    col1,col2 = st.columns([1,2.5])
    with col1:
        st.image("assets/profile.jpeg",width=600)
    with col2:  
        st.markdown("""
        ### I am a Computer Science graduate with hands-on  project experience  in working on end-to-end Data Analytics and Machine Learning projects, including: ###
         - Machine Learning
         - Data Analytics
         - NLP & RAG
         - PowerBI & Excel
        """)

        st.markdown("📍 **Seeking a full-time entry-level opportunity to start my carrer in data analytics and data science and contribute to organization growth.**")

    st.download_button(
        label="📄 Download My Resume for Data Analyst",
        file_name="Sandhya_for_Data_Analyst.pdf",
        data=open("assets/Sandhya_for_Data_Analyst.pdf", "rb"),
        mime="application/pdf",
        
    )
    st.download_button(
        label="📄 Download My Resume for AI/ML and Data science",
        file_name="Sandhya_Resume_for_ML.pdf",
        data=open("assets/Sandhya_Resume_for_ML.pdf", "rb"),
        mime="application/pdf",
        
    )
