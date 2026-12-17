class Book:
    def __init__(self, title, author, copies=1):
        self.title = title
        self.author = author
        self.copies = copies

    def describe(self):
        return f"{self.title} by {self.author} ({self.copies} available)"

    def borrow(self):
        if self.copies > 0:
            self.copies -= 1
            return True
        return False

    def give_back(self):
        self.copies += 1

