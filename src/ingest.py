from pathlib import Path
from pypdf  import PdfReader




DOCUMENTS_PATH = Path("data/documents")
documents={}
def read_pdf(file):
    all_text=""
    reader=PdfReader(file)
    for page in reader.pages:
        text=page.extract_text()
        if text:
            all_text+=text
    return all_text        
for file in DOCUMENTS_PATH.iterdir():
    if file.suffix == ".pdf":
        
        
        
        text=read_pdf(file)
        documents[file.name]=text
            
print(documents)        