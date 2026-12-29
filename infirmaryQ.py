import streamlit as st
from datetime import datetime, date

# ---------------------------------------------------------
# Y.W. Infirmary Queue — ตัวอย่างแอปต้นแบบสำหรับโครงงาน
# พัฒนาโดย Python + Streamlit
# ---------------------------------------------------------

st.set_page_config(
    page_title="Y.R.C Infirmary Queue",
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
if "users" not in st.session_state:
    st.session_state.users = []
if "queue" not in st.session_state:
    st.session_state.queue = []
if "current_user" not in st.session_state:
    st.session_state.current_user = None
if "page" not in st.session_state:
    st.session_state.page = "login"
if "last_ticket" not in st.session_state:
    st.session_state.last_ticket = None

def go(page):
    st.session_state.page = page
    st.rerun()

def header():
    st.markdown("""
    <div class="hero">
      <h1>🏥 Y.R.C Infirmary Queue</h1>
      <p>ระบบคัดกรองอาการเบื้องต้นและจองคิวห้องพยาบาล โรงเรียนยุพราชวิทยาลัย</p>
    </div>
    """, unsafe_allow_html=True)

def user_name():
    u = st.session_state.current_user or {}
    return u.get("name", "ผู้ใช้งาน")

def make_queue_number():
    return f"Q-{len(st.session_state.queue)+1:03d}"

def assess_symptoms(temp, symptoms, detail):
    # กติกาตัวอย่างเพื่อสาธิตการทำงานเท่านั้น ไม่ใช่เกณฑ์วินิจฉัยทางการแพทย์
    urgent_words = ["หายใจลำบาก", "เจ็บหน้าอก", "หมดสติ", "ชัก", "แพ้รุนแรง"]
    if any(x in symptoms for x in urgent_words):
        return "รุนแรง", "ควรแจ้งเจ้าหน้าที่ห้องพยาบาลทันที ไม่ควรรอคิว"
    if temp >= 39 or "ไข้สูง" in symptoms:
        return "รุนแรง", "ควรให้เจ้าหน้าที่ประเมินโดยเร็ว"
    if temp >= 37.5 or len(symptoms) >= 2:
        return "ปานกลาง", "แนะนำให้จองคิวเพื่อให้เจ้าหน้าที่ตรวจประเมิน"
    return "น้อย", "สามารถเลือกจองคิวหรือขอรับคำแนะนำจากเจ้าหน้าที่ได้"

header()

# แถบนำทางสำหรับต้นแบบ
if st.session_state.current_user:
    c1, c2, c3 = st.columns([2, 2, 1])
    with c1:
        st.caption(f"ผู้ใช้งาน: {user_name()}")
    with c2:
        if st.button("หน้าหลัก", use_container_width=True):
            go("symptoms")
    with c3:
        if st.button("ออก", use_container_width=True):
            st.session_state.current_user = None
            go("login")

page = st.session_state.page

# 1. เข้าสู่ระบบ / สมัครบัญชี

# 1. ระบบสมัครสมาชิกและเข้าสู่ระบบ
import hashlib
import secrets

if "users" not in st.session_state:
    st.session_state.users = []
if page in ("login", "register"):
    st.subheader("ระบบบัญชีผู้ใช้งาน")
    if page == "login":
        st.markdown("### 🏥 เข้าสู่ระบบ")
        st.write("ระบบห้องพยาบาล โรงเรียนยุพราชวิทยาลัย")
        with st.form("login_form"):
            username = st.text_input(
                "ชื่อบัญชีผู้ใช้",
                placeholder="กรอกชื่อบัญชีที่สมัครไว้"
            )

            password = st.text_input(
                "รหัสผ่าน",
                type="password"
            )

            login_button = st.form_submit_button(
                "เข้าสู่ระบบ",
                use_container_width=True
            )

        if login_button:
            username = username.strip().lower()
            account = next(
                (
                    u for u in st.session_state.users
                    if u["username"] == username
                ),
                None
            )

            if account is None or not password:
                st.error("ไม่พบบัญชีผู้ใช้ หรือกรอกข้อมูลไม่ครบ")
            else:
                password_hash = hashlib.pbkdf2_hmac(
                    "sha256",
                    password.encode("utf-8"),
                    account["salt"].encode("utf-8"),
                    200_000
                ).hex()

                if secrets.compare_digest(
                    password_hash,
                    account["password_hash"]
                ):
                    st.session_state.current_user = {
                        "name": account["name"],
                        "class": account["class"],
                        "role": account["role"],
                        "username": account["username"]
                    }

                    if account["role"] == "เจ้าหน้าที่ห้องพยาบาล":
                        go("nurse")
                    else:
                        go("symptoms")
                else:
                    st.error("ชื่อบัญชีหรือรหัสผ่านไม่ถูกต้อง")

        st.write("ยังไม่มีบัญชีใช่ไหม?")

        if st.button("สมัครสมาชิกใหม่", use_container_width=True):
            go("register")

    elif page == "register":
        st.markdown("### 📝 สมัครสมาชิก")

        with st.form("register_form"):
            name = st.text_input("ชื่อ-นามสกุล")

            role = st.selectbox(
                "ประเภทบัญชี",
                [
                    "นักเรียน / บุคลากร",
                    "เจ้าหน้าที่ห้องพยาบาล"
                ]
            )

            if role == "นักเรียน / บุคลากร":
                student_class = st.text_input(
                    "ชั้น / ห้อง / เลขที่",
                    placeholder="เช่น ม.4/1 เลขที่ 12"
                )
            else:
                student_class = "เจ้าหน้าที่ห้องพยาบาล"

            username = st.text_input("ตั้งชื่อบัญชีผู้ใช้")

            password = st.text_input(
                "ตั้งรหัสผ่าน (อย่างน้อย 8 ตัวอักษร)",
                type="password"
            )

            confirm_password = st.text_input(
                "ยืนยันรหัสผ่าน",
                type="password"
            )

            register_button = st.form_submit_button(
                "ยืนยันการสมัครสมาชิก",
                use_container_width=True
            )

        if register_button:
            username = username.strip().lower()

            if not name.strip() or not username or not password:
                st.error("กรุณากรอกข้อมูลให้ครบทุกช่อง")

            elif role == "นักเรียน / บุคลากร" and not student_class.strip():
                st.error("กรุณากรอกชั้น ห้อง และเลขที่")

            elif len(password) < 8:
                st.error("รหัสผ่านต้องมีอย่างน้อย 8 ตัวอักษร")

            elif password != confirm_password:
                st.error("รหัสผ่านทั้งสองช่องไม่ตรงกัน")

            elif any(
                u["username"] == username
                for u in st.session_state.users
            ):
                st.error("ชื่อบัญชีนี้มีผู้ใช้งานแล้ว")

            else:
                salt = secrets.token_hex(16)

                password_hash = hashlib.pbkdf2_hmac(
                    "sha256",
                    password.encode("utf-8"),
                    salt.encode("utf-8"),
                    200_000
                ).hex()

                st.session_state.users.append({
                    "name": name.strip(),
                    "class": student_class.strip(),
                    "role": role,
                    "username": username,
                    "salt": salt,
                    "password_hash": password_hash
                })

                st.success("สมัครสมาชิกสำเร็จ! กรุณาเข้าสู่ระบบ")

                st.session_state.page = "login"
                st.rerun()

        if st.button("กลับไปหน้าเข้าสู่ระบบ"):
            go("login")

    st.info(
        "หมายเหตุ: บัญชีในต้นแบบนี้เก็บใน Session "
        "เมื่อรีสตาร์ตแอป ข้อมูลบัญชีอาจหายไป"
    )

# 2. ข้อมูลผู้ใช้และอาการ
elif page == "symptoms":
    st.subheader("2. ข้อมูลผู้ใช้และเลือกอาการ")
    u = st.session_state.current_user or {}
    with st.form("symptom_form"):
        st.text_input("ชื่อ-นามสกุล", value=u.get("name", ""), disabled=True)
        st.text_input("ชั้น / ห้อง / เลขที่", value=u.get("class", ""), disabled=True)
        temp = st.number_input("อุณหภูมิร่างกาย (°C)", min_value=34.0, max_value=43.0, value=36.5, step=0.1)
        symptoms = st.multiselect(
            "เลือกอาการที่กำลังมี",
            ["ไข้สูง", "ไอ / เจ็บคอ", "น้ำมูก / คัดจมูก", "ปวดศีรษะ",
             "ปวดท้อง", "คลื่นไส้ / อาเจียน", "เวียนศีรษะ", "อ่อนเพลีย",
             "ผื่นคัน", "หายใจลำบาก", "เจ็บหน้าอก", "หมดสติ", "ชัก", "แพ้รุนแรง"]
        )
        detail = st.text_area("รายละเอียดเพิ่มเติม (ถ้ามี)", placeholder="อธิบายอาการหรือระยะเวลาที่มีอาการ")
        submitted = st.form_submit_button("ประเมินอาการเบื้องต้น ➜", use_container_width=True)
    if submitted:
        if not symptoms and not detail.strip():
            st.warning("กรุณาเลือกอาการหรือกรอกรายละเอียดอย่างน้อย 1 อย่าง")
        else:
            level, advice = assess_symptoms(temp, symptoms, detail)
            st.session_state.assessment = {
                "temp": temp, "symptoms": symptoms, "detail": detail,
                "level": level, "advice": advice
            }
            go("assessment")

# 3. ผลการประเมิน
elif page == "assessment":
    st.subheader("3. ผลการประเมินอาการเบื้องต้น")
    a = st.session_state.get("assessment")
    if not a:
        st.warning("ยังไม่มีข้อมูลอาการ กรุณากรอกข้อมูลก่อน")
        if st.button("กลับไปกรอกอาการ"):
            go("symptoms")
    else:
        color = {"น้อย":"#2e9d62", "ปานกลาง":"#e3a12d", "รุนแรง":"#d83d4d"}[a["level"]]
        st.markdown(f"""
        <div class="section">
          <div style="font-size:14px;color:#555">ระดับความรุนแรง (การคัดกรองเบื้องต้น)</div>
          <div style="font-size:27px;font-weight:700;color:{color}">{a['level']}</div>
          <div style="height:10px;background:#eee;border-radius:10px;overflow:hidden;margin:10px 0">
            <div style="height:10px;width:{"30%" if a['level']=="น้อย" else "65%" if a['level']=="ปานกลาง" else "100%"};background:{color}"></div>
          </div>
          <b>คำแนะนำ:</b> {a['advice']}
        </div>
        """, unsafe_allow_html=True)
        st.write(f"อุณหภูมิที่กรอก: **{a['temp']:.1f} °C**")
        st.write("อาการ: " + (", ".join(a["symptoms"]) if a["symptoms"] else "ไม่ได้เลือก"))
        if a["detail"]:
            st.write("รายละเอียดเพิ่มเติม: " + a["detail"])
        st.warning("ผลนี้เป็นเพียงการคัดกรองจากข้อมูลที่กรอก ไม่ใช่การวินิจฉัยโรค หากมีอาการรุนแรงหรือกังวล ให้แจ้งเจ้าหน้าที่ทันที")
        if a["level"] == "รุนแรง":
            st.error("โปรดติดต่อเจ้าหน้าที่ห้องพยาบาลทันที และอย่ารอการจองคิวผ่านแอป")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("แก้ไขข้อมูลอาการ", use_container_width=True):
                go("symptoms")
        with c2:
            if st.button("เลือกบริการ / จองคิว", use_container_width=True):
                go("booking")



elif page == "booking":
    st.subheader("4. เลือกบริการและเวลานัดหมาย")

    service = st.radio(
        "เลือกประเภทบริการ",
        [
            "ตรวจรักษาที่ห้องพยาบาล",
            "ทำแผล / ปฐมพยาบาล",
            "รับยา / คำแนะนำ"
        ],
        horizontal=False
    )

    day = st.date_input(
        "วันที่ต้องการเข้ารับบริการ",
        value=date.today()
    )

    slot = st.selectbox(
        "เลือกเวลานัดหมาย",
        [
            "10:30 น.",
            "10:45 น.",
            "11:00 น.",
            "11:15 น.",
            "12:00 น.",
            "13:00 น.",
            "13:15 น."
        ]
    )

    if st.button("ยืนยันการจองคิว", use_container_width=True):
        ticket = make_queue_number()
        a = st.session_state.get("assessment", {})

        item = {
            "ticket": ticket,
            "name": user_name(),
            "class": st.session_state.current_user.get("class", ""),
            "service": service,
            "date": str(day),
            "time": slot,
            "level": a.get("level", "ยังไม่ประเมิน"),
            "symptoms": a.get("symptoms", []),
            "status": "รอเรียกคิว",
            "created": datetime.now().strftime("%d/%m/%Y %H:%M")
        }

        st.session_state.queue.append(item)
        st.session_state.last_ticket = ticket
        go("ticket")

# 5. บัตรคิวและสถานะเรียลไทม์
elif page == "ticket":
    st.subheader("5. บัตรคิวและสถานะ")
    ticket = st.session_state.last_ticket
    item = next((q for q in st.session_state.queue if q["ticket"] == ticket), None)
    if not item:
        st.info("ยังไม่มีรายการจองคิว")
    else:
        st.markdown(f"""
        <div class="section" style="text-align:center">
          <div style="font-size:18px;font-weight:600">บัตรคิวห้องพยาบาล</div>
          <div class="queue-number">
            <div>คิวที่</div><div class="num">{item['ticket']}</div>
          </div>
          <b>{item['service']}</b><br>
          วันที่ {item['date']} เวลา {item['time']}<br>
          <span class="small-muted">สถานะ: {item['status']}</span>
        </div>
        """, unsafe_allow_html=True)
        st.write("กรุณามาตามเวลานัดหมาย หากต้องการเปลี่ยนเวลาให้ติดต่อเจ้าหน้าที่ห้องพยาบาล")
        if st.button("ดูประวัติการจองของฉัน", use_container_width=True):
            go("history")

# ประวัติการรักษา/การจอง
elif page == "history":
    st.subheader("ประวัติการจองคิว")
    mine = [q for q in st.session_state.queue if q["name"] == user_name()]
    if not mine:
        st.info("ยังไม่มีประวัติการจอง")
    for q in reversed(mine):
        with st.expander(f"{q['ticket']} • {q['date']} • {q['status']}"):
            st.write(f"บริการ: {q['service']}")
            st.write(f"เวลานัด: {q['time']}")
            st.write(f"ระดับคัดกรอง: {q['level']}")
            st.caption("หากต้องการเลื่อนนัด กรุณาติดต่อเจ้าหน้าที่ห้องพยาบาลในต้นแบบนี้")

# 6. หน้าจอเจ้าหน้าที่ห้องพยาบาล
elif page == "nurse":
    st.subheader("6. หน้าจอเจ้าหน้าที่ / จัดการคิว")
    queue = st.session_state.queue
    waiting = sum(1 for q in queue if q["status"] == "รอเรียกคิว")
    in_progress = sum(1 for q in queue if q["status"] == "กำลังให้บริการ")
    completed = sum(1 for q in queue if q["status"] == "เสร็จสิ้น")
    m1, m2, m3 = st.columns(3)
    m1.metric("คิวทั้งหมด", len(queue))
    m2.metric("รอเรียก", waiting)
    m3.metric("เสร็จสิ้น", completed)
    st.markdown("#### รายการคิววันนี้")
    if not queue:
        st.info("ยังไม่มีผู้จองคิว")
    for i, q in enumerate(queue):
        with st.container(border=True):
            st.markdown(f"**{q['ticket']} — {q['name']}**")
            st.caption(f"{q['class']} | {q['service']} | {q['date']} {q['time']}")
            st.write(f"ระดับคัดกรอง: {q['level']} | สถานะ: **{q['status']}**")
            c1, c2 = st.columns(2)
            with c1:
                if q["status"] == "รอเรียกคิว":
                    if st.button("เรียกคิว", key=f"call_{i}", use_container_width=True):
                        q["status"] = "กำลังให้บริการ"
                        st.rerun()
            with c2:
                if q["status"] != "เสร็จสิ้น":
                    if st.button("เสร็จสิ้นคิว", key=f"done_{i}", use_container_width=True):
                        q["status"] = "เสร็จสิ้น"
                        st.rerun()
    if st.button("กลับไปหน้าหลักเจ้าหน้าที่", use_container_width=True):
        go("nurse")

st.markdown("---")
st.caption("ต้นแบบเพื่อการศึกษา | Python • Streamlit • GitHub | โรงเรียนยุพราชวิทยาลัย")
