from pypdf import PdfReader
from google import genai
import streamlit as st

#-------------- Read the PDF once / อ่าน PDF ครั้งเดียว --------------
@st.cache_data
def load_pages():
    reader = PdfReader("data/mechanics.pdf")
    pages_data = []
    for page_number in range(len(reader.pages)):
        text = reader.pages[page_number].extract_text()
        if len(text) >= 20:
            pages_data.append({"page": page_number, "text": text})
    return pages_data

#-------------- Search / ค้นหา --------------
def search(word, pages_data):
    results = []
    for item in pages_data:
        count = item["text"].lower().count(word.lower())
        if count > 0:
            results.append((count, item["page"]))
    results.sort(reverse=True)
    return results[:3]

#-------------- Ask AI / ถาม AI --------------
def ask_ai(question, top, pages_data):
    context = ""
    for count, page in top:
        for item in pages_data:
            if item["page"] == page:
                context += "\n[หน้า " + str(page) + "]\n" + item["text"]

    client = genai.Client()
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input="ตอบจากเนื้อหานี้เท่านั้น และบอกเลขหน้า\n"
              + context + "\nคำถาม: " + question
    )
    return interaction.output_text

#-------------- Web page / หน้าเว็บ --------------
st.title("📚 Study Assistant")
pages_data = load_pages()

word = st.text_input("คำค้น (เช่น equilibrium)")
question = st.text_input("คำถาม")

if st.button("ถาม"):
    if word == "" or question == "":
        st.warning("กรอกทั้งคำค้นและคำถาม")
    else:
        top = search(word, pages_data)
        if len(top) == 0:
            st.warning("ไม่เจอคำนี้")
        else:
            for count, page in top:
                st.write("หน้า", page, "เจอ", count, "ครั้ง")
            try:
                with st.spinner("กำลังคิด..."):
                    st.markdown(ask_ai(question, top, pages_data))
            except Exception as error:
                st.error("AI ตอบไม่ได้ตอนนี้ ลองใหม่อีกครั้ง")
                st.write(error)