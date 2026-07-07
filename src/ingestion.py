from pypdf import PdfReader
import re
# Base loader Class 
class Loader:
    def load(self,filePath):
        raise NotImplementedError("subclasses must implement the load method")
    def text(self):
        raise NotImplementedError("subclasses must implement the load method")

# concrete Loader 
class PDFLoader(Loader):
    def __init__(self,filepath):
        self.file_path = filepath
        self.pdf = self.load(filepath)
        self.output =""
        self.text()
    def load(self,filePath):
        return PdfReader(filePath)
    def text (self):
        if self.output:
            return self.output
        for i, page in enumerate(self.pdf.pages):
            content = page.extract_text() or ""
            self.output += f"-----page {i + 1}-----:\n{content}\n\n"
        return self.output
    @property
    def page_count(self):
        return(len(self.pdf.pages))
    @property
    def metadata(self):
        return{
            "filepath" : self.file_path,
            "page_count":self.page_count,
            "info" : self.pdf.matadata
        }

class TxtLoader(Loader):
    def __init__(self,filepath) -> None:
        self.file_path = filepath
        self.output = ""
        self.text()
    
    def load(self,filepath):
        with open(filepath,"r",encoding = "utf-8") as f:
            return f.read()
    def text(self):
        if self.output:
            return self.output
        self.output = self.load(self.file_path)
        return self.output

#----Factory---------------

class LoaderFactory:
    _registry = {
        "pdf" : PDFLoader,
        "txt" : TxtLoader,
        "md"  : TxtLoader
    }
    
    @staticmethod
    def create(filepath)->Loader:
        ext =  ext = filepath.split(".")[-1].lower()
        if ext not in LoaderFactory._registry:
            raise ValueError(
                f"Unsupported file type '.{ext}'"
                f"Available: {list(LoaderFactory._registry.keys())}"
            )
        return LoaderFactory._registry[ext](filepath)
    @staticmethod
    def register(ext: str, cls):
        """Register a new loader at runtime."""
        LoaderFactory._registry[ext] = cls
        print(f"Registered new loader: .{ext}")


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
