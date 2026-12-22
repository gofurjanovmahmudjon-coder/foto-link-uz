import requests
import streamlit as st

st.title("📸 Foto-Link Generator")
st.write("Rasmni tanlang — men unga internet havola (URL) yasab beraman.")

rasm = st.file_uploader("Rasm yuklang (JPG, PNG):", type=["jpg", "jpeg", "png"])

if rasm is not None:
    st.image(rasm, caption="Siz tanlagan rasm", width=250)
    
    if st.button("Link yaratish"):
        with st.spinner("Yuklanmoqda..."):
            try:
                headers = {
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                }
                javob = requests.post(
                    "https://0x0.st",
                    headers=headers,
                    files={"file": ("rasm.jpg", rasm.getvalue())}
                )
                
                if javob.status_code == 200 and javob.text.startswith("https://"):
                    link = javob.text.strip()
                    st.success("Tayyor! Linkni nusxalab oling:")
                    st.code(link)
                    st.markdown(f"[Rasmni havola orqali ochish]({link})")
                else:
                    st.error(f"Xatolik yuz berdi ({javob.status_code}). Qayta urinib ko'ring.")
            except Exception as e:
                st.error(f"Ulanishda xatolik: {e}")
