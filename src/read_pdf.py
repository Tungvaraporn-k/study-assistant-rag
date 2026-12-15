from pypdf import PdfReader

reader = PdfReader("data/mechanics.pdf")

print("จำนวณหน้า:", len(reader.pages))

first_page = reader.pages[0]
text = first_page.extract_text() #ดึงตัวหนังสือออกจากหน้า

print(text)