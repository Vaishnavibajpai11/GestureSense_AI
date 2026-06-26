import streamlit as st

# ---------------------------------
# Page Configuration
# ---------------------------------
st.set_page_config(
    page_title="GestureSense AI",
    page_icon="🤟",
    layout="wide"
)

# ---------------------------------
# Custom CSS
# ---------------------------------
st.markdown("""
<style>

/* Remove top padding */
.block-container{
    padding-top:4rem;
}

/* Title */
.hero-title{
    font-size:60px;
    font-weight:800;
    color:#2563EB;
    text-align:center;
}

/* Subtitle */
.hero-subtitle{
    font-size:26px;
    font-weight:600;
    color:#1F2937;
    text-align:center;
}

/* Tagline */
.hero-tagline{
    font-size:24px;
    color:#2563EB;
    font-style:italic;
    text-align:center;
    margin-top:10px;
}

/* Description */
.hero-description{
    font-size:19px;
    color:#4B5563;
    text-align:center;
    max-width:900px;
    margin:auto;
    line-height:1.8;
}

/* Welcome text */
.welcome{
    text-align:center;
    font-size:26px;
    font-weight:500;
    color:#6B7280;
    margin-bottom:10px;
}

/* Section Heading */

.section-title{
    text-align:center;
    font-size:42px;
    font-weight:700;
    color:#2563EB;
    margin-top:90px;
}

.section-description{
    text-align:center;
    font-size:20px;
    color:#6B7280;
    margin-bottom:40px;
}

/* Feature Card */

.feature-card{
    background:#FFFFFF;
    border:1px solid #E5E7EB;
    border-radius:20px;
    padding:30px;
    text-align:center;
    min-height:250px;
    transition:0.3s;
    box-shadow:0px 4px 12px rgba(0,0,0,0.05);
}

.feature-card:hover{
    transform:translateY(-8px);
    box-shadow:0px 10px 25px rgba(37,99,235,0.15);
    border:1px solid #2563EB;
}

.feature-icon{
    font-size:42px;
}

.feature-title{
    font-size:24px;
    font-weight:700;
    color:#1F2937;
    margin-top:15px;
}

.feature-text{
    font-size:17px;
    color:#6B7280;
    margin-top:12px;
    line-height:1.7;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# Hero Section
# ---------------------------------

st.markdown('<p class="welcome">👋 Welcome to</p>', unsafe_allow_html=True)

st.markdown(
    '<div class="hero-title">🤟 GestureSense AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-subtitle">AI-Powered Sign Language Recognition System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-tagline">"Transforming Gestures into Meaningful Communication"</div>',
    unsafe_allow_html=True
)

st.write("")

st.markdown("""
<div class="hero-description">

GestureSense AI leverages <b>Artificial Intelligence</b>,
<b>Computer Vision</b>, and <b>Machine Learning</b> to recognize
sign language gestures in real time and convert them into
readable text, making communication more accessible,
inclusive, and seamless.

</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# Buttons
col1, col2, col3 = st.columns([1,1,1])

with col2:

    left, right = st.columns(2)

    with left:
        if st.button("🚀 Launch GestureSense AI", use_container_width=True):
            st.switch_page("pages/2_Live_Recognition.py")

    with right:
        if st.button("📖 Learn More", use_container_width=True):
            st.switch_page("pages/1_Learn_More.py")
            
# ============================================================
# WHY GESTURESENSE AI
# ============================================================

st.markdown(
    '<div class="section-title">✨ Why GestureSense AI?</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">Designed to make communication smarter, faster, and more accessible through Artificial Intelligence.</div>',
    unsafe_allow_html=True
)

features = [

("🤖",
"AI Recognition",
"Accurately recognizes sign language gestures using a trained machine learning model."),

("✋",
"Hand Tracking",
"Tracks all 21 hand landmarks in real time using MediaPipe technology."),

("📷",
"Computer Vision",
"Captures and processes live webcam frames with OpenCV for fast recognition."),

("⚡",
"Real-Time Detection",
"Provides instant predictions with minimal delay for a smooth user experience."),

("📝",
"Sentence Formation",
"Combines recognized gestures into meaningful words and complete sentences."),

("🌍",
"Accessibility",
"Helps bridge communication between deaf and hearing communities.")
]

# First Row
col1, col2, col3 = st.columns(3)

for col, feature in zip([col1, col2, col3], features[:3]):
    icon, title, text = feature
    with col:
        st.markdown(f"""
        <div class="feature-card">
            <div class="feature-icon">{icon}</div>
            <div class="feature-title">{title}</div>
            <div class="feature-text">{text}</div>
        </div>
        """, unsafe_allow_html=True)

st.write("")

# Second Row
col4, col5, col6 = st.columns(3)

for col, feature in zip([col4, col5, col6], features[3:]):
    icon, title, text = feature
    with col:
        st.markdown(f"""
        <div class="feature-card">
            <div class="feature-icon">{icon}</div>
            <div class="feature-title">{title}</div>
            <div class="feature-text">{text}</div>
        </div>
        """, unsafe_allow_html=True)
