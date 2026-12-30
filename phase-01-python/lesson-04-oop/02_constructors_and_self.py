class Document:
    def __init__(self, filename, content):
        self.filename = filename
        self.content = content

    def display_details(self):
        print(f"Filename: {self.filename}")
        print(f"Content: {self.content}")

    def word_count(self):
        return len(self.content.split())


document_1 = Document(
    "ai_intro.txt",
    "Artificial intelligence is transforming software engineering."
)

document_2 = Document(
    "rag_notes.txt",
    "Retrieval augmented generation combines retrieval and generation."
)

document_1.display_details()
print("Word count:", document_1.word_count())

print()

document_2.display_details()
print("Word count:", document_2.word_count())