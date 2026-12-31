import sys

books = [
    {"book": "Fantastic Beasts", "author": "J. K. Rowling"},
    {"book": "The Lord of the Rings", "author": "J. R. R. Tolkien"},
    {"book": "1984", "author": "George Orwell"},
    {"book": "Harry Potter", "author": "J. K. Rowling"},
]


def go_filter(_books: list[dict], author: str):
    return list(filter(lambda book: book["author"] == author, _books))


def go_sort(_books: list[dict], sort_by: str):
    return sorted(_books, key=lambda book: book[sort_by])


def print_result(_books: list[dict]):
    normalized = list(
        map(
            lambda book: {
                "Книга": book["book"].strip().capitalize(),
                "Автор": book["author"],
            },
            _books,
        )
    )
    print("Книга — Автор")
    for book in normalized:
        for k in book.values():
            print(f"{k}", end=" ")
        print("")


if len(sys.argv) < 3:
    print("Error: action is required")
    sys.exit(1)

action = sys.argv[1]
res: list = []
if action == "filter":
    res = go_filter(books, sys.argv[2])
elif action == "sort" and sys.argv[2] in ("author", "book"):
    res = go_sort(books, sys.argv[2])
print_result(res)
