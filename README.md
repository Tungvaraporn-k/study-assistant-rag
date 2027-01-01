# Study Assistant (RAG)

A web app that answers questions about my Engineering Mechanics course notes (Thai and English).

## Features
- Reads a 188-page PDF with pypdf
- Finds the top 3 pages by keyword count
- Gemini answers from those pages and cites page numbers
- Simple web page built with Streamlit

## How to run (Windows)
1. `python -m venv venv`
2. `.\venv\Scripts\python.exe -m pip install -r requirements.txt`
3. Set the `GEMINI_API_KEY` environment variable
4. Put your PDF at `data/mechanics.pdf` (course files are not included)
5. `.\venv\Scripts\python.exe -m streamlit run src/app.py`

## Limitations
- Keyword search only, so you need to enter a keyword as well as a question
- Cannot read pictures or diagrams
- Accuracy is not measured yet

## Next
- Accuracy test set
- Support multiple files
- Practice questions and answer checking

Built step by step with AI assistance.
