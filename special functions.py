class Book:
    def __init__(self, name, writer, pages):
        self.name=name
        self.writer=writer
        self.pages=pages
        
        def __len__(self):
            return int(self.pages)
b=("Harry potter", "J.K rowling", 378)

print(len(b))