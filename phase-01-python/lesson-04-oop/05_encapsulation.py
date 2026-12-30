class Document:
    def __init__(self, filename, content):
        self.filename = filename
        self._content = content

    @property
    def filename(self):
        return self._filename

    @filename.setter
    def filename(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Filename must be a non-empty string")

        self._filename = value.strip()

    @property
    def content(self):
        return self._content

    @content.setter
    def content(self, value):
        if not isinstance(value, str):
            raise TypeError("Content must be a string")

        self._content = value

    def word_count(self):
        return len(self._content.split())


document = Document(
    "report.txt",
    "Python is useful for building AI applications."
)

print(document.filename)
print(document.content)
print(document.word_count())

document.filename = "updated_report.txt"

print(document.filename)

try:
    document.filename = ""
except ValueError as error:
    print("Validation error:", error)