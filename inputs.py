import base64
from pathlib import Path
from docx import Document
from openpyxl import load_workbook

def file_to_block(path):
    p = Path(path)
    ext = p.suffix.lower()

    if ext == ".pdf":
        data = base64.standard_b64encode(p.read_bytes()).decode()
        return {
            "type": "document",
            "source": {"type": "base64", "media_type": "application/pdf", "data": data},
        }

    if ext == ".docx":
        text = "\n".join(par.text for par in Document(path).paragraphs)
    elif ext == ".xlsx":
        wb = load_workbook(path, data_only=True)
        lines = []
        for ws in wb:
            lines.append(f"## Sheet: {ws.title}")
            for row in ws.iter_rows(values_only=True):
                lines.append(",".join("" if c is None else str(c) for c in row))
        text = "\n".join(lines)
    else:  # .txt, .csv, .md, code files
        text = p.read_text(encoding="utf-8")

    return {"type": "text", "text": f'<file name="{p.name}">\n{text}\n</file>'}