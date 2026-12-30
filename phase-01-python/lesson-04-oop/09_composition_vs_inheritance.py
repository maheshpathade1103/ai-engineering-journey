class TextExtractor:
    def extract(self, content):
        return content.strip()


class TextCleaner:
    def clean(self, text):
        return " ".join(text.split())


class DocumentProcessor:
    def __init__(self, extractor, cleaner):
        self.extractor = extractor
        self.cleaner = cleaner

    def process(self, content):
        extracted_text = self.extractor.extract(content)
        cleaned_text = self.cleaner.clean(extracted_text)

        return cleaned_text


extractor = TextExtractor()
cleaner = TextCleaner()

processor = DocumentProcessor(
    extractor,
    cleaner
)

result = processor.process(
    "  Artificial    Intelligence   is   useful.  "
)

print(result)