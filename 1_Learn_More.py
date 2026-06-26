import streamlit as st

st.set_page_config(
    page_title="Learn More | GestureSense AI",
    page_icon="🤟",
    layout="wide"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>

.main {
    background-color: white;
}

.hero {
    text-align: center;
    padding-top: 40px;
    padding-bottom: 50px;
}

.hero h1{
    color:#1565C0;
    font-size:48px;
    margin-bottom:15px;
}

.hero p{
    font-size:22px;
    color:#555555;
    max-width:850px;
    margin:auto;
    line-height:1.8;
}

.info-card{
    background:white;
    padding:35px;
    border-radius:20px;
    box-shadow:0px 4px 18px rgba(0,0,0,0.08);
    margin-top:40px;
}

.info-card h2{
    color:#1565C0;
}

.info-card p{
    font-size:18px;
    line-height:1.9;
    color:#444444;
}

</style>
""", unsafe_allow_html=True)

# ---------- Hero ----------

st.markdown("""
<div class="hero">

<h1>Discover GestureSense AI</h1>

<p>
Learn how GestureSense AI is making communication more accessible
through intelligent sign language recognition.
</p>

</div>
""", unsafe_allow_html=True)

# ---------- First Section ----------

st.markdown("""
<div class="info-card">

<h2>What is GestureSense AI?</h2>

<p>
GestureSense AI is an AI-powered web application that recognizes supported
Indian Sign Language gestures in real time and converts them into readable text.
It is designed to make communication easier, faster, and more accessible for
everyone by reducing communication barriers through intelligent gesture recognition.
</p>

</div>
""", unsafe_allow_html=True)


# ---------- WHY GESTURESENSE AI ----------

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("""
<style>

.section-title{
    text-align:center;
    color:#1565C0;
    font-size:40px;
    font-weight:bold;
    margin-bottom:10px;
}

.section-subtitle{
    text-align:center;
    color:#666666;
    font-size:20px;
    margin-bottom:50px;
}

.feature-card{
    background:white;
    padding:30px;
    border-radius:18px;
    box-shadow:0 4px 15px rgba(0,0,0,0.08);
    text-align:center;
    height:330px;
    transition:0.3s;
}

.feature-card:hover{
    transform:translateY(-8px);
}

.feature-card h1{
    font-size:45px;
}

.feature-card h3{
    color:#1565C0;
}

.feature-card p{
    color:#555;
    font-size:17px;
    line-height:1.7;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="section-title">
Why GestureSense AI?
</div>

<div class="section-subtitle">
Designed to make communication more natural, accessible, and effortless.
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="feature-card">

    <h1>❤️</h1>

    <h3>Bridges Communication</h3>

    <p>
    Helps reduce communication barriers between sign language users and others,
    making everyday interactions easier.
    </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">

    <h1>⚡</h1>

    <h3>Real-Time Recognition</h3>

    <p>
    Recognizes supported gestures instantly through your webcam,
    providing quick and seamless interaction.
    </p>

    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="feature-card">

    <h1>🎯</h1>

    <h3>Easy to Use</h3>

    <p>
    No complicated setup.
    Open the application, allow camera access,
    and begin signing.
    </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">

    <h1>🌍</h1>

    <h3>Built for Accessibility</h3>

    <p>
    Created with the vision of making communication
    more inclusive for everyone.
    </p>

    </div>
    """, unsafe_allow_html=True)
    

# ---------- HOW IT WORKS ----------

st.markdown("<br><br><br>", unsafe_allow_html=True)

st.markdown("""
<style>

.step-card{
    background:#f8fbff;
    padding:25px;
    border-radius:18px;
    text-align:center;
    border:1px solid #dbeafe;
    min-height:220px;
}

.step-icon{
    font-size:55px;
}

.step-title{
    color:#1565C0;
    font-size:22px;
    font-weight:bold;
    margin-top:10px;
    margin-bottom:10px;
}

.step-text{
    color:#555555;
    font-size:17px;
    line-height:1.7;
}

.arrow{
    text-align:center;
    font-size:45px;
    color:#1565C0;
    margin-top:80px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="section-title">
How GestureSense AI Works
</div>

<div class="section-subtitle">
A simple four-step process designed for a smooth and effortless experience.
</div>
""", unsafe_allow_html=True)

c1, a1, c2, a2, c3, a3, c4 = st.columns([3,1,3,1,3,1,3])

with c1:
    st.markdown("""
    <div class="step-card">
        <div class="step-icon">📷</div>
        <div class="step-title">Open Camera</div>
        <div class="step-text">
        Allow camera access to begin detecting hand gestures.
        </div>
    </div>
    """, unsafe_allow_html=True)

with a1:
    st.markdown('<div class="arrow">→</div>', unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="step-card">
        <div class="step-icon">✋</div>
        <div class="step-title">Perform a Sign</div>
        <div class="step-text">
        Show a supported sign clearly in front of the camera.
        </div>
    </div>
    """, unsafe_allow_html=True)

with a2:
    st.markdown('<div class="arrow">→</div>', unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="step-card">
        <div class="step-icon">🧠</div>
        <div class="step-title">AI Recognition</div>
        <div class="step-text">
        GestureSense AI analyzes the gesture instantly.
        </div>
    </div>
    """, unsafe_allow_html=True)

with a3:
    st.markdown('<div class="arrow">→</div>', unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class="step-card">
        <div class="step-icon">📝</div>
        <div class="step-title">View the Result</div>
        <div class="step-text">
        The recognized gesture is displayed as readable text.
        </div>
    </div>
    """, unsafe_allow_html=True)
    

# ---------- REAL WORLD APPLICATIONS ----------

st.markdown("<br><br><br>", unsafe_allow_html=True)

st.markdown("""
<div class="section-title">
Real-World Applications
</div>

<div class="section-subtitle">
GestureSense AI can make communication more accessible across different environments.
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

applications = [
    ("🏫", "Education", "Supporting inclusive learning environments for students and educators."),
    ("🏥", "Healthcare", "Helping healthcare professionals communicate more effectively with patients."),
    ("🏢", "Workplaces", "Encouraging accessible communication in professional environments."),
    ("👨‍👩‍👧", "Everyday Life", "Making daily conversations easier between sign language users and others.")
]

for col, (icon, title, desc) in zip([col1, col2, col3, col4], applications):
    with col:
        st.markdown(f"""
        <div class="feature-card">
            <h1>{icon}</h1>
            <h3>{title}</h3>
            <p>{desc}</p>
        </div>
        """, unsafe_allow_html=True)