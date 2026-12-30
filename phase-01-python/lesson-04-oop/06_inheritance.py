class Document:
    def __init__(self, filename, content):
        self.filename = filename
        self.content = content

    def get_details(self):
        return f"Document: {self.filename}"

    def extract_text(self):
        return self.content


class PDFDocument(Document):
    def __init__(self, filename, content, page_count):
        super().__init__(filename, content)
        self.page_count = page_count

    def get_details(self):
        return (
            f"PDF: {self.filename}, "
            f"Pages: {self.page_count}"
        )


class TextDocument(Document):
    def get_details(self):
        return f"Text file: {self.filename}"


pdf = PDFDocument(
    "report.pdf",
    "AI Engineering concepts",
    10
)

text = TextDocument(
    "notes.txt",
    "Python programming concepts"
)

print(pdf.get_details())
print(pdf.extract_text())

print(text.get_details())
print(text.extract_text())

print(isinstance(pdf, Document))
print(isinstance(pdf, PDFDocument))