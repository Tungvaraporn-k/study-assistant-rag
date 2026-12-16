from pypdf import PdfReader

reader = PdfReader("data/mechanics.pdf")

print("จำนวณหน้า:", len(reader.pages))

for page_number in range(5):
    page = reader.pages[page_number]
    text = page.extract_text()
    print("==== หน้า", page_number, "====")
    print("จำนวณตัวอักษร:",len(text))