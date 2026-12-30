class Document:
    supported_formats = ["pdf", "txt", "docx"]

    def __init__(self, filename, content):
        self.filename = filename
        self.content = content

    # Instance method
    def get_filename(self):
        return self.filename

    # Class method
    @classmethod
    def get_supported_formats(cls):
        return cls.supported_formats

    # Alternate constructor
    @classmethod
    def from_text(cls, filename, text):
        return cls(filename, text)

    # Static method
    @staticmethod
    def is_valid_filename(filename):
        allowed_extensions = (".pdf", ".txt", ".docx")
        return filename.lower().endswith(allowed_extensions)


document = Document("report.pdf", "AI Engineering")

print(document.get_filename())

print(Document.get_supported_formats())

new_document = Document.from_text(
    "notes.txt",
    "Python OOP notes"
)

print(new_document.filename)

print(Document.is_valid_filename("report.pdf"))
print(Document.is_valid_filename("report.exe"))