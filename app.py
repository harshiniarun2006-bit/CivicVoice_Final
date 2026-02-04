import streamlit as st
from gtts import gTTS
import base64

# 1. DESIGN
st.set_page_config(page_title="CivicVoice", page_icon="🎙️")
st.markdown("<style>.stApp{background-color:#FFFFFF!important;} h1,h2,h3,p,span,label{color:#002D5A!important;font-weight:600;} .stButton>button{border-radius:30px;background-color:#002D5A!important;color:#FFFFFF!important;}</style>", unsafe_allow_html=True)

# 2. VOICE ENGINE
def speak(text, lang_code):
    tts = gTTS(text=text, lang=lang_code)
    tts.save("res.mp3")
    with open("res.mp3", "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
        st.markdown(f'<audio src="data:audio/mp3;base64,{b64}" autoplay="true"></audio>', unsafe_allow_html=True)

# 3. APP LOGIC
if "step" not in st.session_state: st.session_state.step = "lang"

st.title("🇮🇳 CivicVoice AI")

if st.session_state.step == "lang":
    choice = st.radio("Select Language", ["Hindi (हिन्दी)", "Tamil (தமிழ்)", "Bengali (বাংলা)"])
    if st.button("Confirm"):
        st.session_state.lang = choice
        st.session_state.step = "mic"
        st.rerun()

elif st.session_state.step == "mic":
    st.write(f"### 🎙️ {st.session_state.lang}: Speak Now")
    st.audio_input("Record")
    if st.button("Simulate Match"):
        st.session_state.step = "reply"
        st.rerun()

elif st.session_state.step == "reply":
    msgs = {"Hindi (हिन्दी)": ("hi", "नमस्ते! मुझे आपके लिए योजना मिली है। आवेदन करने के लिए हाँ दबाएं।"), "Tamil (தமிழ்)": ("ta", "வணக்கம்! விண்ணப்பிக்க ஆம் அழுத்தவும்."), "Bengali (বাংলা)": ("bn", "নমস্কার! আবেদন করতে হ্যাঁ টিপুন।")}
    info = msgs[st.session_state.lang]
    st.success(info[1])
    speak(info[1], info[0])
    if st.button("YES (हाँ)"):
        st.session_state.step = "camera"
        st.rerun()

elif st.session_state.step == "camera":
    st.write("### 📸 Show ID to Camera")
    img = st.camera_input("Scan")
    if img:
        st.balloons()
        st.success("Submitted Successfully! / सफलतापूर्वक जमा हुआ!")
        speak("बधाई हो! आपका आवेदन जमा हो गया है।", "hi")
