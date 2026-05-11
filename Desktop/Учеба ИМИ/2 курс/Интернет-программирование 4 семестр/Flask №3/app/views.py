from flask import render_template, request, redirect, url_for
from app.database import db, Book


def index_page():
    return render_template("index.html")

def book_list():
    query = db.select(Book) # 1. Подготавливаем запрос к базе [cite: 107]
    books = db.session.execute(query).scalars() # 2. Получаем список книг [cite: 108]
    return render_template("book_list.html", books=books) # 3. Отдаем список в шаблон [cite: 109]

def book_edit():
    book = Book()
    if request.method == 'POST':
        book.name = request.form["name"]
        db.session.add(book)
        db.session.commit()
        return redirect(url_for("book_list"))
    return render_template("book_edit.html")

def book_delete(pk):
    book = db.get_or_404(Book, pk)
    if request.method == 'POST':
        db.session.delete(book)
        db.session.commit()
        return redirect(url_for("book_list"))
    return render_template("book_delete.html", book=book)
