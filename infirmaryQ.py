import streamlit as st
from datetime import datetime, date

# ---------------------------------------------------------
# Y.W. Infirmary Queue — ตัวอย่างแอปต้นแบบสำหรับโครงงาน
# พัฒนาโดย Python + Streamlit
# ---------------------------------------------------------

st.set_page_config(
    page_title="Y.W. Infirmary Queue",
    page_icon="🏥",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# สีและรูปแบบหน้าจอ
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&display=swap');
html, body, [class*="css"] {font-family: 'Prompt', sans-serif;}
.stApp {background: #fff8fc;}
.main .block-container {max-width: 760px; padding-top: 1.2rem; padding-bottom: 2rem;}
.hero {
    background: linear-gradient(120deg,#9d245f,#d94b91);
    color: white; padding: 22px 20px; border-radius: 18px;
    text-align: center; margin-bottom: 18px;
    box-shadow: 0 5px 18px rgba(157,36,95,.15);
}
.hero h1 {font-size: 25px; margin: 0; font-weight: 700;}
.hero p {font-size: 13px; margin: 5px 0 0;}
.section {
    background: white; border: 1px solid #f0d8e5; border-radius: 15px;
    padding: 17px; margin: 12px 0; box-shadow: 0 2px 8px rgba(80,20,50,.04);
}
.queue-number {
    background: #fff0f7; border: 2px dashed #d94b91; border-radius: 16px;
    text-align: center; padding: 22px; margin: 12px 0;
}
.queue-number .num {font-size: 42px; font-weight: 700; color: #9d245f; line-height: 1.2;}
.small-muted {color:#777; font-size:12px;}
div.stButton > button {
    border-radius: 10px; border: 0; font-weight: 600;
    background: #a52b68; color: white; min-height: 42px;
}
div.stButton > button:hover {background:#7f1e4e; color:white;}
[data-testid="stMetric"] {background:#fff0f7; padding:10px; border-radius:12px;}
</style>
""", unsafe_allow_html=True)

# ข้อมูลเริ่มต้นสำหรับการทดลอง
