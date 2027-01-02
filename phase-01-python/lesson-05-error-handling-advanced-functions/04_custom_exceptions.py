class DocumentError(Exception):
    """Base exception for document-related failures."""


class UnsupportedFormatError(DocumentError):
    """Raised when a document format is unsupported."""


class EmptyDocumentError(DocumentError):
    """Raised when a document contains no usable content."""


def process_document(filename: str, content: str) -> str:

    allowed_formats = (".pdf", ".txt", ".docx")

    if not filename.lower().endswith(allowed_formats):
        raise UnsupportedFormatError(
            f"Unsupported document format: {filename}"
        )

    if not content.strip():
        raise EmptyDocumentError(
            "Document content cannot be empty"
        )

    return f"Successfully processed {filename}"


try:
    result = process_document(
        "report.exe",
        "Sample content"
    )

    print(result)

except UnsupportedFormatError as error:
    print("Format error:", error)

except EmptyDocumentError as error:
    print("Content error:", error)

except DocumentError as error:
    print("Document error:", error)