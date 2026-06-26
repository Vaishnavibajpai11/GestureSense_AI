import streamlit as st

st.set_page_config(
    page_title="Documentation | GestureSense AI",
    page_icon="📚",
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

.doc-card{
    background:white;
    border-radius:20px;
    padding:30px;
    margin-bottom:25px;
    border:1px solid #E5E7EB;
    box-shadow:0 4px 10px rgba(0,0,0,0.05);
}

.doc-title{
    color:#1565C0;
    font-size:28px;
    font-weight:bold;
    margin-bottom:15px;
}

.doc-text{
    color:#555;
    font-size:18px;
    line-height:1.8;
}

</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">📚 Documentation</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Everything you need to know to use GestureSense AI effectively.</div>',
    unsafe_allow_html=True
)

# Overview
st.markdown("""
<div class="doc-card">
<div class="doc-title">📌 Overview</div>
<div class="doc-text">
GestureSense AI is an AI-powered sign language recognition system that helps convert supported hand gestures into readable text in real time, making communication more accessible and inclusive.
</div>
</div>
""", unsafe_allow_html=True)

# How to Use
st.markdown("""
<div class="doc-card">
<div class="doc-title">🚀 How to Use</div>
<div class="doc-text">
1. Open the <b>Live Recognition</b> page.<br><br>
2. Allow camera access if prompted.<br><br>
3. Position your hand clearly in front of the camera.<br><br>
4. Perform a supported sign steadily.<br><br>
5. View the recognized output on the screen.
</div>
</div>
""", unsafe_allow_html=True)

# Tips
st.markdown("""
<div class="doc-card">
<div class="doc-title">💡 Tips for Better Recognition</div>
<div class="doc-text">
• Ensure good lighting.<br><br>
• Keep only one hand inside the camera frame.<br><br>
• Avoid fast hand movements.<br><br>
• Use a plain background whenever possible.
</div>
</div>
""", unsafe_allow_html=True)

# Limitations
st.markdown("""
<div class="doc-card">
<div class="doc-title">⚠️ Current Limitations</div>
<div class="doc-text">
GestureSense AI recognizes the gestures that are supported by the trained model. Recognition quality may vary depending on lighting conditions, camera quality, hand visibility, and gesture clarity.
</div>
</div>
""", unsafe_allow_html=True)