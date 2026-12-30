from dataclasses import dataclass, field


@dataclass
class Document:
    filename: str
    content: str
    page_count: int = 1
    tags: list[str] = field(default_factory=list)


document_1 = Document(
    filename="report.pdf",
    content="AI Engineering concepts",
    page_count=10
)

document_2 = Document(
    filename="notes.txt",
    content="Python OOP notes"
)

document_1.tags.append("AI")

print(document_1)
print(document_2)

print(document_1.filename)
print(document_1.tags)
print(document_2.tags)