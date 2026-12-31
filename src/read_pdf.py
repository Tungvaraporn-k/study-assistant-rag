from pypdf import PdfReader
from google import genai

client = genai.Client()

#เปิดไฟล์
reader = PdfReader("data/mechanics.pdf")

print("จำนวณหน้า:", len(reader.pages))

#----------------เก็บข้อความ------------------
pages_data = []
for page_number in range(len(reader.pages)):
    text = reader.pages[page_number].extract_text()
    if len(text) >= 20:
        pages_data.append({"page": page_number, "text": text})

print("เก็บได้:", len(pages_data), "หน้า")

#--------------ฟังชันก์ค้นหา 3 อันดับ(เก็บ count page)------------------
def search(word):
    results = []
    for item in pages_data:
        count = item["text"].lower().count(word.lower())
        if count > 0:
            results.append((count, item["page"]))
    results.sort(reverse=True)
    return results[:3]

#--------------ถามคำค้นวนซ้ำเรื่อยๆ------------------
def ask_ai(question, top):
    context = ""
    for count, page in top:
        for item in pages_data:
            if item["page"] == page:
                context += "\n[หน้า " + str(page) + "]\n" + item["text"]

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input="ตอบจากเนื้อหานี้เท่านั้น และบอกเลขหน้า\n"
              + context + "\nคำถาม: " + question
    )
    return interaction.output_text


while True:
    word = input("ค้นหาคำว่า (กด Enter เพื่อออก): ")
    if word == "":
        break

    top = search(word)
    if len(top) == 0:
        print("ไม่เจอคำนี้")
        continue

    for count, page in top:
        print("หน้า", page, "เจอ", count, "ครั้ง")

    question = input("ถามอะไรเกี่ยวกับคำนี้: ")
    print(ask_ai(question, top))