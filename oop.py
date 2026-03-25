
# 1. Create class Author with: name, email, bio. Add to_dict() and __repr__()
# 2. Create class Book with: title, isbn, year. It should have a reference to an Author object. Add to_dict()
# 3. Create class User with: username, email. Add a set_password(raw) method that stores a hashed version,
# and check_password(raw) that verifies it
 
# 1. Create class Author
class Author:
    def __init__(self, name, email, bio):
        self.name = name
        self.email = email
        self.bio = bio

    # function to_dict
    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "bio": self.bio
        }

    # function __repr__
    def __repr__(self):
        return f"Author(name='{self.name}', email='{self.email}', bio='{self.bio}')"


# 2. Create class Book
class Book:
    def __init__(self, title, isbn, year, author):
        self.title = title
        self.isbn = isbn
        self.year = year
        self.author = author   # reference to Author object

    # function to_dict
    def to_dict(self):
        return {
            "title": self.title,
            "isbn": self.isbn,
            "year": self.year,
            "author": self.author.to_dict()
        }


# 3. Create class User
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.password = None

    # set password 
    def set_password(self, raw):
        self.password = raw

    # check password
    def check_password(self, raw):
        return self.password == raw

#create objectS

Author1 = Author("Racheal Nalweyiso", "rachealnalweyiso.com", "A writer")

Book1 = Book("Python Basics", "391", 2026, Author1)

User1 = User("#racheal@25", "rachealnalweyiso.com")
User1.set_password("#racheal@25")


#print the  outputs

print(Author1)
print(Author1.to_dict())

print(Book1.to_dict())

print(User1.check_password("#racheal@25"))

print(User1.check_password("#racheal@26"))