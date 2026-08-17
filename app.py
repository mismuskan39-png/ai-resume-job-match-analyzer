import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="AI Resume & Job Match Analyzer",
    page_icon="📄"
)

st.title("📄 AI Resume & Job Match Analyzer")
st.write(
    "Compare resume skills with job requirements and identify "
    "matching skills and skill gaps."
)

resume_skills = st.text_area(
    "Enter Resume Skills",
    placeholder="Example: MS Excel, Communication, Recruitment, Python, Data Analysis"
)

job_requirements = st.text_area(
    "Enter Job Requirements",
    placeholder="Example: Recruitment, Communication, MS Excel, HR Analytics, Teamwork"
)

if st.button("Analyze Match"):
    if resume_skills.strip() and job_requirements.strip():

        resume_words = {
            word.strip().lower()
            for word in resume_skills.split(",")
            if word.strip()
        }

        job_words = {
            word.strip().lower()
            for word in job_requirements.split(",")
            if word.strip()
        }

        matching_skills = resume_words.intersection(job_words)
        missing_skills = job_words - resume_words

        if job_words:
            match_percentage = (
                len(matching_skills) / len(job_words)
            ) * 100
        else:
            match_percentage = 0

        st.subheader("📊 Results")

        st.metric(
            "Skill Match Percentage",
            f"{match_percentage:.1f}%"
        )

        st.write("### ✅ Matching Skills")
        if matching_skills:
            for skill in sorted(matching_skills):
                st.write(f"- {skill.title()}")
        else:
            st.write("No direct matching skills found.")

        st.write("### ⚠️ Skill Gaps")
        if missing_skills:
            for skill in sorted(missing_skills):
                st.write(f"- {skill.title()}")
        else:
            st.write("No major skill gaps found.")

    else:
        st.warning("Please enter both resume skills and job requirements.")import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="AI Resume & Job Match Analyzer",
    page_icon="📄"
)

st.title("📄 AI Resume & Job Match Analyzer")
st.write(
    "Compare resume skills with job requirements and identify "
    "matching skills and skill gaps."
)

resume_skills = st.text_area(
    "Enter Resume Skills",
    placeholder="Example: MS Excel, Communication, Recruitment, Python, Data Analysis"
)

job_requirements = st.text_area(
    "Enter Job Requirements",
    placeholder="Example: Recruitment, Communication, MS Excel, HR Analytics, Teamwork"
)

if st.button("Analyze Match"):
    if resume_skills.strip() and job_requirements.strip():

        resume_words = {
            word.strip().lower()
            for word in resume_skills.split(",")
            if word.strip()
        }

        job_words = {
            word.strip().lower()
            for word in job_requirements.split(",")
            if word.strip()
        }

        matching_skills = resume_words.intersection(job_words)
        missing_skills = job_words - resume_words

        if job_words:
            match_percentage = (
                len(matching_skills) / len(job_words)
            ) * 100
        else:
            match_percentage = 0

        st.subheader("📊 Results")

        st.metric(
            "Skill Match Percentage",
            f"{match_percentage:.1f}%"
        )

        st.write("### ✅ Matching Skills")
        if matching_skills:
            for skill in sorted(matching_skills):
                st.write(f"- {skill.title()}")
        else:
            st.write("No direct matching skills found.")

        st.write("### ⚠️ Skill Gaps")
        if missing_skills:
            for skill in sorted(missing_skills):
                st.write(f"- {skill.title()}")
        else:
            st.write("No major skill gaps found.")

    else:
        st.warning("Please enter both resume skills and job requirements.")
