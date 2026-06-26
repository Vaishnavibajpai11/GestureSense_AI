import streamlit as st

st.set_page_config(
    page_title="About | GestureSense AI",
    page_icon="👩‍💻",
    layout="wide"
)

st.markdown("""
<style>

.block-container{
    padding-top:3rem;
}

.title{
    text-align:center;
    color:#1565C0;
    font-size:48px;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:#666;
    font-size:20px;
    margin-bottom:40px;
}

.about-card{
    background:white;
    border:1px solid #E5E7EB;
    border-radius:20px;
    padding:35px;
    box-shadow:0 4px 12px rgba(0,0,0,0.05);
    margin-bottom:25px;
}

.card-title{
    color:#1565C0;
    font-size:28px;
    font-weight:bold;
    margin-bottom:15px;
}

.card-text{
    color:#555;
    font-size:18px;
    line-height:1.8;
}

.tech{
    display:inline-block;
    background:#EAF2FF;
    color:#1565C0;
    padding:10px 18px;
    margin:8px;
    border-radius:30px;
    font-weight:600;
}

.footer{
    text-align:center;
    margin-top:50px;
    color:#888;
    font-size:16px;
}

</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">👩‍💻 About GestureSense AI</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">Building a more inclusive future through Artificial Intelligence.</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="about-card">

<div class="card-title">
🎯 Our Mission
</div>

<div class="card-text">

GestureSense AI is designed to bridge communication gaps by translating supported sign language gestures into readable text using Artificial Intelligence and Computer Vision.

Our goal is to make communication more accessible, inclusive, and user-friendly through modern AI technologies.

</div>

</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="about-card">

<div class="card-title">
🛠 Technologies Used
</div>

<div style="margin-top:20px;">

<span class="tech">Python</span>
<span class="tech">OpenCV</span>
<span class="tech">MediaPipe</span>
<span class="tech">Streamlit</span>
<span class="tech">Scikit-learn</span>
<span class="tech">Machine Learning</span>

</div>

</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="about-card">

<div class="card-title">
✨ Project Highlights
</div>

<div class="card-text">

✔ Real-time hand landmark detection<br><br>

✔ AI-based sign language recognition<br><br>

✔ Interactive web interface<br><br>

✔ User-friendly and accessible design

</div>

</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer">

Developed as an AI & Computer Vision project using modern Machine Learning techniques.

<br><br>

Made with ❤️ using Python, AI, and Computer Vision.

</div>
""", unsafe_allow_html=True)