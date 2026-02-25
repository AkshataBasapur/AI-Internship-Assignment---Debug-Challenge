from crewai.tools import tool
from langchain_community.document_loaders import PyPDFLoader

@tool
def read_financial_pdf(path: str) -> str:
    """
    Reads and returns full PDF content
    """
    loader = PyPDFLoader(path)
    docs = loader.load()

    full_text = ""
    for doc in docs:
        content = doc.page_content
        
        while "\n\n" in content:
            content = content.replace("\n\n", "\n")
        
        full_text += content + "\n"

    return full_text