class Document:
    def display(self):
        print("Processing document")


class AIModel:
    def generate_response(self):
        print("Generating AI response...")


document_1 = Document()
document_2 = Document()

model = AIModel()

document_1.display()
document_2.display()
model.generate_response()

print(type(document_1))
print(isinstance(document_1, Document))