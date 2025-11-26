import streamlit as st
import pdfplumber
import pandas as pd
import re
import spacy
import os
from sentence_transformers import SentenceTransformer, util

# -------------------- Login System --------------------
users = {
    "recruiter@example.com": {"password": "recruiter123", "role": "Recruiter"},
    "applicant@example.com": {"password": "applicant123", "role": "Applicant"}
}

def login():
    st.title("🔐 Welcome to ResuMate")
    st.subheader("Select Your Role to Continue")

    role = st.radio("Select Role", ["Recruiter", "Applicant"])

    if role == "Recruiter":
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        if st.button("Login as Recruiter"):
            if email in users and users[email]["password"] == password and users[email]["role"] == "Recruiter":
                st.session_state["logged_in"] = True
                st.session_state["role"] = "Recruiter"
                st.session_state["email"] = email
                st.success(f"Logged in as {users[email]['role']}")
                st.experimental_rerun()
            else:
                st.error("Invalid credentials")

    elif role == "Applicant":
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        if st.button("Login as Applicant"):
            if email in users and users[email]["password"] == password and users[email]["role"] == "Applicant":
                st.session_state["logged_in"] = True
                st.session_state["role"] = "Applicant"
                st.session_state["email"] = email
                st.success(f"Logged in as {users[email]['role']}")
                # st.experimental_rerun()
            else:
                st.error("Invalid credentials")

if "logged_in" not in st.session_state:
    login()
    st.stop()

# -------------------- NLP and BERT --------------------
nlp = spacy.load("en_core_web_sm")
bert_model = SentenceTransformer("all-MiniLM-L6-v2")

# -------------------- Job Descriptions --------------------
job_descriptions = {
    "Software Engineer": "Design, develop, and maintain software applications using Python, Java, and C++. Requires experience in version control (Git), databases (SQL, MongoDB), web development (HTML, CSS, JavaScript), and software testing.",
    "Data Scientist": "Develop and optimize machine learning models, process large datasets using Python, R, and SQL, data visualization (Tableau, Power BI), and TensorFlow is important,SAS,Hadoop,Spark,STAN.",
    "Mechanical Engineer": "Design mechanical systems using CAD software, simulate performance with tools like ANSYS, and oversee manufacturing. Knowledge in thermodynamics, fluid mechanics, and material science is required.",
    "Electrical Engineer": "Work on circuit design, PCB layout, and power systems. Must understand microcontrollers (Arduino, Raspberry Pi), simulation software (Multisim, LTSpice), and safety standards.",
    "Civil Engineer": "Plan and design infrastructure projects using AutoCAD and STAAD Pro. Understand structural analysis, geotechnical engineering, and building codes.",
    "Cyber Security Engineer": "Implement firewalls, conduct vulnerability assessments, and secure networks. Skills needed include ethical hacking, penetration testing, cryptography, and tools like Wireshark, Metasploit, and Nmap.",
    "AI/ML Engineer": "Build and deploy AI models using deep learning frameworks (TensorFlow, PyTorch). Understand computer vision, NLP(Natural Language Processing),Data Modeling,SciPy,R,Unit Testing, and reinforcement learning. Proficiency in Python, data preprocessing, and model tuning is key.",
    "Electronics Engineer": "Design embedded systems with microcontrollers, develop firmware in C/C++, and test circuits. Tools include Altium Designer, Proteus, and oscilloscopes.",
    "Chemical Engineer": "Optimize chemical production using simulation tools (Aspen Plus), ensure plant safety, and manage reactions. Familiarity with thermodynamics, kinetics, and process control is essential.",
    "Aerospace Engineer": "Design aircraft/spacecraft using tools like CATIA, simulate aerodynamics, and test propulsion systems. Requires knowledge in control systems, materials, and fluid dynamics."
}

# -------------------- Course Mapping --------------------
course_mapping = {
    "Python": "https://www.coursera.org/learn/python",
    "Java": "https://www.udemy.com/course/java-programming/",
    "SQL": "https://www.codecademy.com/learn/learn-sql",
    "Machine Learning": "https://www.coursera.org/learn/machine-learning",
    "Data Science": "https://www.coursera.org/specializations/jhu-data-science",
    "React": "https://www.udemy.com/course/react-the-complete-guide-incl-redux/",
    "JavaScript": "https://www.codecademy.com/learn/introduction-to-javascript",
    "Cyber Security": "https://www.coursera.org/specializations/cyber-security",
    "Deep Learning": "https://www.coursera.org/specializations/deep-learning",
    "Embedded Systems": "https://www.coursera.org/learn/intro-embedded-systems",
    "Cloud Computing": "https://www.coursera.org/specializations/cloud-computing",
    "TensorFlow": "https://www.coursera.org/learn/introduction-tensorflow",
    "PyTorch": "https://www.udemy.com/course/pytorch-for-deep-learning-and-computer-vision/",
    "Penetration Testing": "https://www.udemy.com/course/penetration-testing/",
    "Network Security": "https://www.coursera.org/learn/network-security",
    "Git": "https://www.coursera.org/learn/introduction-git-github",
    "MongoDB": "https://university.mongodb.com/",
    "HTML": "https://www.codecademy.com/learn/learn-html",
    "CSS": "https://www.codecademy.com/learn/learn-css",
    "Tableau": "https://www.coursera.org/learn/data-visualization-tableau",
    "Power BI": "https://www.coursera.org/learn/power-bi",
    "Pandas": "https://www.coursera.org/learn/data-analysis-with-python",
    "Scikit-learn": "https://www.udemy.com/course/machine-learning-with-scikit-learn/",
    "AutoCAD": "https://www.udemy.com/course/autocad-course/"
}

youtube_playlist_mapping = {
    "Python": "https://img.youtube.com/vi/WGJJIrtnfpk/0.jpg",
    "Java": "https://img.youtube.com/vi/eIrMbAQSU34/0.jpg",
    "SQL": "https://img.youtube.com/vi/7S_tz1z_5bA/0.jpg",
    "Machine Learning": "https://img.youtube.com/vi/GwIo3gDZCVQ/0.jpg",
    "Data Science": "https://img.youtube.com/vi/X3paOmcrTjQ/0.jpg",
    "Cyber Security": "https://img.youtube.com/vi/1Tzv6QOYVtU/0.jpg",
    "Deep Learning": "https://img.youtube.com/vi/aircAruvnKk/0.jpg",
    "TensorFlow": "https://img.youtube.com/vi/tPYj3fFJGjk/0.jpg",
    "PyTorch": "https://img.youtube.com/vi/1cZxZ7lG6SE/0.jpg",
    "Git": "https://img.youtube.com/vi/USjZcfj8yxE/0.jpg",
    "MongoDB": "https://img.youtube.com/vi/oSIv-E60NiU/0.jpg",
    "HTML": "https://img.youtube.com/vi/pQN-pnXPaVg/0.jpg",
    "CSS": "https://img.youtube.com/vi/yfoY53QXEnI/0.jpg",
    "Tableau": "https://img.youtube.com/vi/pejCoOZj2ms/0.jpg",
    "Power BI": "https://img.youtube.com/vi/AGrl-H87pRU/0.jpg",
    "Pandas": "https://img.youtube.com/vi/ZyhVh-qRZPA/0.jpg",
    "Scikit-learn": "https://img.youtube.com/vi/0Lt9w-BxKFQ/0.jpg",
    "AutoCAD": "https://img.youtube.com/vi/CtcTjS-E8jU/0.jpg"
}




def extract_text_from_pdf(uploaded_file):
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text.strip()

def extract_details(text):
    email_pattern = r"[a-zA-Z0-9+_.-]+@[a-zA-Z0-9.-]+"
    phone_pattern = r"\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}"

    email = re.findall(email_pattern, text)
    phone = re.findall(phone_pattern, text)

    doc = nlp(text)
    name = "Not found"
    skills = []
    education = []
    experience = []

    for ent in doc.ents:
        if ent.label_ == "PERSON":
            name = ent.text
        elif ent.label_ in ["ORG", "EDUCATION"]:
            education.append(ent.text)
        elif ent.label_ in ["DATE", "WORK_OF_ART"]:
            experience.append(ent.text)

    skill_keywords = list(course_mapping.keys())
    skills = [word for word in text.split() if word in skill_keywords]

    return {
        "Name": name,
        "Email": email[0] if email else "Not found",
        "Phone": phone[0] if phone else "Not found",
        "Skills": skills,
        "Education": education,
        "Experience": experience
    }

def compute_weighted_similarity(job_desc, resume_text):
    job_embedding = bert_model.encode(job_desc, convert_to_tensor=True)
    resume_embedding = bert_model.encode(resume_text, convert_to_tensor=True)
    similarity_score = util.pytorch_cos_sim(job_embedding, resume_embedding).item()
    return similarity_score * 100

# -------------------- Role-Based Interface --------------------
role = st.session_state["role"]
email = st.session_state["email"]

st.sidebar.title("Navigation")
st.sidebar.write(f"👤 {role} - {email}")
if st.sidebar.button("Logout"):
    st.session_state.clear()
    st.experimental_rerun()

if role == "Recruiter":
    st.header("Recruiter Dashboard")
    st.write("📋 View applicant data or post job descriptions (Coming Soon)")
    excel_file = "resume_data.xlsx"
    if os.path.exists(excel_file):
        df = pd.read_excel(excel_file)
        st.dataframe(df)
    else:
        st.info("No resumes uploaded yet.")

elif role == "Applicant":
    st.title("📄 Resume Upload & Job Matching")

    desired_job = st.selectbox("Select Job Role", options=list(job_descriptions.keys()), index=0)
    job_desc = job_descriptions[desired_job]
    st.text_area("Selected Job Description", job_desc, height=150, disabled=True)

    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if uploaded_file:
        st.success("File uploaded successfully!")
        extracted_text = extract_text_from_pdf(uploaded_file)
        details = extract_details(extracted_text)
        match_score = compute_weighted_similarity(job_desc, extracted_text)

        # st.subheader("Extracted Details")
        # st.table(pd.DataFrame([details]))

        st.subheader("Job Matching Score")
        st.metric(label="Match Percentage", value=f"{match_score:.2f}%")

        st.subheader("📚 Suggested Courses for Missing Skills")
        expected_skills = [skill for skill in course_mapping.keys() if skill in job_desc]
        missing_skills = [skill for skill in expected_skills if skill not in details["Skills"]]

        if missing_skills:
            for skill in missing_skills:
                st.markdown(f"### 🔧 {skill}")
                col1, col2 = st.columns([1, 3])
                with col1:
                    if skill in youtube_playlist_mapping:
                        st.image(youtube_playlist_mapping[skill], width=100)
                with col2:
                    st.markdown(
                        f"**[Coursera/Udemy Course](" + course_mapping.get(skill, "#") + ")**  ")
                    st.markdown(
                        f"**[YouTube Playlist](" + youtube_playlist_mapping.get(skill, "#").replace('img.youtube.com/vi/', 'www.youtube.com/watch?v=').replace('/0.jpg', '') + ")**")
        else:
            st.success("Your resume covers all the major expected skills for this role!")

        excel_file = "resume_data.xlsx"
        if os.path.exists(excel_file):
            existing_df = pd.read_excel(excel_file)
            updated_df = pd.concat([existing_df, pd.DataFrame([details])], ignore_index=True)
        else:
            updated_df = pd.DataFrame([details])

        updated_df.to_excel(excel_file, index=False)
        st.success("Resume details saved to Excel successfully!")

        with st.expander("View Extracted Text"):
            st.text_area("Extracted Text", extracted_text, height=300)
