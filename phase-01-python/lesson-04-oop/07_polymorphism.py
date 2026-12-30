class PDFProcessor:
    def process(self, filename):
        return f"Extracting text from PDF: {filename}"


class WordProcessor:
    def process(self, filename):
        return f"Extracting text from Word: {filename}"


class TextProcessor:
    def process(self, filename):
        return f"Reading text file: {filename}"


def process_document(processor, filename):
    result = processor.process(filename)
    print(result)


processors = [
    PDFProcessor(),
    WordProcessor(),
    TextProcessor()
]

filenames = [
    "report.pdf",
    "report.docx",
    "notes.txt"
]

for processor, filename in zip(processors, filenames):
    process_document(processor, filename)