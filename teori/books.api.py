from flask import Flask, jsonify, request

app = Flask(__name__)

books = [
    {"id": 1, "title": "Flask Web"}
]

# READ
@app.get("/api/books")
def get_books():
    return jsonify(books)

# CREATE
@app.post("/api/books")
def add_book():
    data = request.get_json()

    book = {
        "id": len(books) + 1,
        "title": data["title"]
    }

    books.append(book)

    return jsonify(book), 201

# UPDATE
@app.put("/api/books/<int:book_id>")
def update_book(book_id):
    for book in books:
        if book["id"] == book_id:
            book["title"] = request.json["title"]
            return jsonify(book)

    return jsonify({"error": "Not found"}), 404

# DELETE
@app.delete("/api/books/<int:book_id>")
def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return "", 204

    return jsonify({"error": "Not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)