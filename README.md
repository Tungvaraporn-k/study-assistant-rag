# Study Assistant (RAG)

Ask questions about my Engineering Mechanics course notes (Thai and English).

## What works now
- Reads a 188-page PDF with pypdf
- Finds the top 3 pages by keyword count
- Gemini answers from those pages and cites page numbers

## How to run
1. `python -m venv venv` then `venv\Scripts\activate`
2. `python -m pip install -r requirements.txt`
3. Set the `GEMINI_API_KEY` environment variable
4. Put your PDF at `data/mechanics.pdf` (course files are not included)
5. `python src/read_pdf.py`

## Limitations
- Keyword search only, so a whole sentence may find nothing
- Cannot read pictures or diagrams

## Next
- Accuracy test set
- Web page with Streamlit

Built step by step with AI assistance.
