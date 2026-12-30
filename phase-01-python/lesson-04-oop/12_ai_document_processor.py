from dataclasses import dataclass, field
from abc import ABC, abstractmethod


# Structured document data
@dataclass
class Document:
    filename: str
    content: str
    document_type: str
    tags: list[str] = field(default_factory=list)

    def __post_init__(self):
        if not self.filename.strip():
            raise ValueError("Filename cannot be empty")

        if not self.content.strip():
            raise ValueError("Document content cannot be empty")

        if self.document_type not in {"txt", "pdf", "docx"}:
            raise ValueError("Unsupported document type")


# Abstraction
class TextExtractor(ABC):

    @abstractmethod
    def extract(self, document: Document) -> str:
        pass


# Concrete extractor
class BasicTextExtractor(TextExtractor):

    def extract(self, document: Document) -> str:
        # Demonstration only.
        # Real PDF/DOCX extraction requires specialized libraries.
        return document.content


# Text cleaning component
class TextCleaner:

    def clean(self, text: str) -> str:
        return " ".join(text.split())


# Processing result
@dataclass
class ProcessingResult:
    filename: str
    cleaned_text: str
    word_count: int
    status: str


# Main application service
class DocumentProcessor:

    def __init__(
        self,
        extractor: TextExtractor,
        cleaner: TextCleaner
    ):
        self.extractor = extractor
        self.cleaner = cleaner

    def process(self, document: Document) -> ProcessingResult:

        extracted_text = self.extractor.extract(document)

        cleaned_text = self.cleaner.clean(extracted_text)

        word_count = len(cleaned_text.split())

        return ProcessingResult(
            filename=document.filename,
            cleaned_text=cleaned_text,
            word_count=word_count,
            status="completed"
        )


def main():

    document = Document(
        filename="ai_engineering.txt",
        content="""
        Artificial     Intelligence is transforming
        software engineering.

        Python is widely used for building
        LLM applications.
        """,
        document_type="txt",
        tags=["AI", "Python", "LLM"]
    )

    extractor = BasicTextExtractor()
    cleaner = TextCleaner()

    processor = DocumentProcessor(
        extractor=extractor,
        cleaner=cleaner
    )

    result = processor.process(document)

    print("Processing Result")
    print("-----------------")
    print("Filename:", result.filename)
    print("Cleaned Text:", result.cleaned_text)
    print("Word Count:", result.word_count)
    print("Status:", result.status)


if __name__ == "__main__":
    main()