class Book:
    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self._copies = copies

    @property
    def available(self):
        return self._copies

    def borrow(self):
        if self._copies > 0:
            self._copies -= 1

    @classmethod
    def from_line(cls, line):
        title, author, copies = line.strip().split(";")
        return cls(title, author, int(copies))

    def describe(self):
        return f"{self.title} by {self.author} ({self.available} available)"
