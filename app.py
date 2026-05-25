import streamlit as st
import pandas as pd

from database import create_database, insert_result, fetch_results, clear_results
from resume_parser import extract_resume_text
from nlp_utils import clean_text, extract_skills
from matcher import calculate_similarity, get_skill_match

st.markdown("""
<style>
.stApp {
    background-color: #f5f7fa;
}

h1 {
    color: #1f4e79;
}

.stButton>button {
    background-color: #1f4e79;
    color: white;
    border-radius: 10px;
    padding: 10px 20px;
}

.stTextArea textarea {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


st.set_page_config(
    page_title="SmartHire Resume Screening Tool",
    page_icon="📄",
    layout="wide"
)

create_database()

st.title("📄 SmartHire: AI-Based Resume Screening Tool")
st.write("Upload resumes and compare them with a job description using NLP and Machine Learning.")


menu = st.sidebar.selectbox(
    "Navigation",
    ["Home", "Screen Resumes", "View Results", "About Project"]
)


if menu == "Home":
    st.header("Welcome to SmartHire")
    st.write("""
    SmartHire is an AI-based resume screening system that helps recruiters 
    shortlist candidates by comparing resumes with a job description.
    """)

    st.subheader("Main Features")
    stul = """
    - Upload multiple resumes
    - Extract text from PDF, DOCX, and TXT files
    - Extract candidate skills
    - Match resumes with job description
    - Rank candidates by match score
    - Store results in SQLite database
    - Download screening report as CSV
    """
    st.markdown(stul)


elif menu == "Screen Resumes":
    st.header("Resume Screening")

    job_description = st.text_area("Enter Job Description", height=200)

    uploaded_files = st.file_uploader(
        "Upload Resumes",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    if st.button("Screen Resumes"):
        if not job_description:
            st.warning("Please enter a job description.")

        elif not uploaded_files:
            st.warning("Please upload at least one resume.")

        else:
            clear_results()

            cleaned_jd = clean_text(job_description)
            required_skills = extract_skills(cleaned_jd)

            results = []

            for uploaded_file in uploaded_files:
                resume_text = extract_resume_text(uploaded_file)
                cleaned_resume = clean_text(resume_text)

                resume_skills = extract_skills(cleaned_resume)
                matched_skills, missing_skills = get_skill_match(required_skills, resume_skills)

                similarity_score = calculate_similarity(cleaned_jd, cleaned_resume)

                final_score = similarity_score

                insert_result(
                    uploaded_file.name,
                    resume_skills,
                    matched_skills,
                    missing_skills,
                    final_score
                )

                results.append({
                    "File Name": uploaded_file.name,
                    "Extracted Skills": ", ".join(resume_skills),
                    "Matched Skills": ", ".join(matched_skills),
                    "Missing Skills": ", ".join(missing_skills),
                    "Match Score": final_score
                })

            result_df = pd.DataFrame(results)
            result_df = result_df.sort_values(by="Match Score", ascending=False)

            st.success("Resume screening completed successfully!")
            st.dataframe(result_df, use_container_width=True)

            csv = result_df.to_csv(index=False).encode("utf-8")
            st.download_button(
                "Download Report as CSV",
                csv,
                "resume_screening_report.csv",
                "text/csv"
            )


elif menu == "View Results":
    st.header("Stored Screening Results")

    rows = fetch_results()

    if rows:
        df = pd.DataFrame(
            rows,
            columns=[
                "File Name",
                "Extracted Skills",
                "Matched Skills",
                "Missing Skills",
                "Match Score"
            ]
        )

        df = df.sort_values(by="Match Score", ascending=False)
        st.dataframe(df, use_container_width=True)

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download Stored Results",
            csv,
            "stored_resume_results.csv",
            "text/csv"
        )

    else:
        st.info("No results found. Please screen resumes first.")


elif menu == "About Project":
    st.header("About This Project")

    st.write("""
    This project uses Natural Language Processing and Machine Learning techniques 
    to automate resume screening.
    """)

    st.subheader("Algorithms Used")
    st.write("""
    - TF-IDF Vectorization
    - Cosine Similarity
    - Keyword-based Skill Extraction
    """)

    st.subheader("Technology Used")
    st.write("""
    - Python
    - Streamlit
    - Scikit-learn
    - SQLite
    - NLP
    """)