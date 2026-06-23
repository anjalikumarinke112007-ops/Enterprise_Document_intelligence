import os
import google.generativeai as genai

API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=API_KEY)

from fastapi import FastAPI, UploadFile, File
from fastapi import FastAPI
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader
import os

app = FastAPI()
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.get("/")
def home():
    return {"message": "Enterprise Document Intelligence Platform"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    return {
        "filename": file.filename,
        "message": "PDF uploaded successfully"
    }

@app.get("/read-pdf/{filename}")
def read_pdf(filename: str):

    file_path = f"uploads/{filename}"

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return {
        "filename": filename,
        "text": text[:3000]
    }
@app.get("/search")
def search_pdf(query: str, filename: str):

    file_path = f"uploads/{filename}"

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    text = text.lower()
    query = query.lower()

    if query in text:
        return {
            "result": f"'{query}' found in document"
        }

    return {
        "result": f"'{query}' not found"
    }
@app.get("/ask-pdf")
def ask_pdf(filename: str, question: str):

    file_path = f"uploads/{filename}"

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
    Document:
    {text[:10000]}

    Question:
    {question}

    Answer from the document only.
    """

    response = model.generate_content(prompt)

    return {
        "answer": response.text
    }
@app.get("/summary")
def summarize_pdf(filename: str):

    file_path = f"uploads/{filename}"

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
    Summarize this document in 5 bullet points:

    {text[:10000]}
    """

    response = model.generate_content(prompt)

    return {
        "summary": response.text
    }
@app.get("/download-summary")
def download_summary(filename: str):

    file_path = f"uploads/{filename}"

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    model = genai.GenerativeModel("gemini-2.5-flash")

    response = model.generate_content(
        f"Summarize this document in 5 bullet points:\n\n{text[:10000]}"
    )

    summary = response.text

    pdf_name = "summary.pdf"

    doc = SimpleDocTemplate(pdf_name)

    styles = getSampleStyleSheet()

    content = [
        Paragraph(
            summary,
            styles["BodyText"]
        )
    ]

    doc.build(content)

    return FileResponse(
        pdf_name,
        media_type="application/pdf",
        filename="summary.pdf"
    )