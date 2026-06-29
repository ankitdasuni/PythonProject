from pypdf import PdfReader
import re

class Loader:
    def __init__(self,filepath):
        self.file_path = filepath
        self.pdf = PdfReader(filepath)
        self.output =""
        self.text()
    def text (self):
        for i, page in enumerate(self.pdf.pages):
            content = page.extract_text() or ""
            self.output += f"-----page {i + 1}-----:\n{content}\n\n"
        return self.output



class Cleaner :
    def __init__(self, pdfobj:Loader):
        self.obj = pdfobj

    def clean_text(self) -> str:
        """
        Clean text while preserving meaning.
        """
        text = self.obj.output
        # Normalize line endings
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        # Replace tabs with spaces
        text = text.replace("\t", " ")
        # Remove multiple spaces
        text = re.sub(r"[ ]{2,}", " ", text)
        # Remove extra blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)
        # Strip spaces around lines
        lines = [line.strip() for line in text.split("\n")]
        # Remove empty lines
        lines = [line for line in lines if line]
        return "\n".join(lines)
