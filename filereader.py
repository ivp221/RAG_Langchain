from pathlib import Path
from typing import List
from langchain_core.documents import Document
from pypdf import PdfReader

def read_pdf_text(path_pdf : str|Path) -> str :
    path = Path(path_pdf)
    if not path.exists():
        raise FileNotFoundError("PDF not found : {path}")

    reader = PdfReader(str(path))
    text_parts = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(text_parts)

def read_multiple_paths(pdf_paths : List[str|Path]) -> List[Document]:
    docs : List[Document] = []
    for path in pdf_paths:
        path_obj = Path(path)
        text = read_pdf_text(path_obj)
        docs.append(Document(page_content=text,metadata = {"source" : str(path_obj)}))
    return docs

DOC_PATHS = ["pdfs/root_mind.pdf"]
print(read_multiple_paths(DOC_PATHS))