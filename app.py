
import streamlit as st

st.set_page_config(
    page_title="Abdul Rehaman | Developer",
    page_icon="🚀",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080d1b, #111b35);
    color: white;
}
h1, h2, h3, p, li {
    color: white !important;
}
.hero {
    padding: 45px 20px;
    text-align: center;
    border: 1px solid #33466b;
    border-radius: 20px;
    background: #14213d;
}
.hero h1 {
    font-size: 42px;
    color: #70b7ff !important;
}
.tag {
    color: #9dcaff;
    font-size: 18px;
}
.project {
    background: #172744;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #33466b;
    min-height: 160px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>Hi, I'm Shaik Abdul Rehaman 👋</h1>
    <p class="tag">Aspiring Software Developer | Python | AI & ML</p>
    <p>Building technology, learning every day,
    and turning ideas into real-world products.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.header("👨‍💻 About Me")
st.write("""
I am a Computer Science Engineering student specializing
in Artificial Intelligence and Machine Learning.

I am passionate about Python, software development,
Artificial Intelligence and building useful products.
""")

st.header("🎓 Education")
st.write("""
**B.Tech – Computer Science Engineering (AI & ML)**

Chaitanya Bharathi Institute of Technology

CGPA: 8.19 | Expected Graduation: 2028
""")

st.header("⚡ Technical Skills")
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Programming")
    st.write("Python • Java • C")

with col2:
    st.subheader("Core Concepts")
    st.write("DSA • DBMS • AI • ML")

with col3:
    st.subheader("Development")
    st.write("Web Development • Full Stack")

st.header("🚀 My Projects")

projects = [
    ("📰 Fake News Detection",
     "AI/ML project to classify news as real or fake.",
     "In Progress"),
    ("💧 Aquaguard Pro",
     "IoT-based smart water tank monitoring and motor control concept.",
     "Prototype Planning"),
    ("🛡️ SENTRIX",
     "Intelligent system monitoring and controlled self-healing mini-project.",
     "Mini Project"),
    ("🤖 Nexera AI",
     "An AI-powered learning platform concept designed for students.",
     "Concept / Planning")
]

for name, description, status in projects:
    st.markdown(f"""
    <div class="project">
        <h3>{name}</h3>
        <p>{description}</p>
        <p><b>Status:</b> {status}</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")

st.header("🌟 My Vision")
st.write("""
My goal is to become a skilled software professional,
develop practical AI-powered applications and build
innovative technology products through Nexera AI.
""")

st.header("📬 Connect With Me")

st.markdown("""
- **Email:** shaikabdulrehaman238@gmail.com
- **LinkedIn:** [My LinkedIn Profile](https://linkedin.com/in/shaik-abdul-rehaman-37ab802a4)
- **GitHub:** [AbdulRehaman238](https://github.com/AbdulRehaman238)
""")

st.divider()
st.caption("© 2026 Shaik Abdul Rehaman | Built with Python ❤️")
