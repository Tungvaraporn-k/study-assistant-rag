from pypdf import PdfReader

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
while True:
    word = input("ค้นหาคำว่า (กด Enter เพื่อออก): ")
    if word == "":
        break

    top = search(word)
#--------------ผลลัพธ์------------------
    if len(top) == 0:
        print("ไม่เจอคำนี้")

    for count, page in top:
        print("หน้า", page, "เจอ", count, "ครั้ง")