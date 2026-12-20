from docx import Document
import json
from openpyxl import Workbook
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer

def save_docx(text,path):
    doc=Document()
    for line in text.split("\n"):
        doc.add_paragraph(line)
    doc.save(path)
    
def save_pdf(text,path):
    styles=getSampleStyleSheet()
    story=[]
    for line in text.split("\n"):
        safe=line.replace("&","&amp;").replace("<","&alt;").replace(">","&gt;")
        story.append(Paragraph(safe or " ",styles["Normal"]))
        story.append(Spacer(1,6))
    SimpleDocTemplate(path).build(story)
    
def save_xlsx(json_text,path):
    cleaned=json_text.strip().removeprefix("```json").removesuffix("```").strip()
    rows=json.loads(cleaned)
    wb=Workbook()
    ws=wb.active
    headers=list(rows[0].keys())
    ws.append(headers)
    for row in rows:
        ws.append([row.get(h) for h in headers])
    wb.save(path)
    
    