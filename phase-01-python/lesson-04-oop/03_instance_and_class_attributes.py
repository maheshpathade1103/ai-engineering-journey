class Document:
    # Class attribute
    supported_formats = ["pdf", "txt", "docx"]

    def __init__(self, filename, content):
        # Instance attributes
        self.filename = filename
        self.content = content


document_1 = Document("report.pdf", "First document")
document_2 = Document("notes.txt", "Second document")

print(document_1.filename)
print(document_2.filename)

print(Document.supported_formats)

print(document_1.supported_formats)
print(document_2.supported_formats)

# Changing an instance attribute
document_1.filename = "updated_report.pdf"

print(document_1.filename)
print(document_2.filename)