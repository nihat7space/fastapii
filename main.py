from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from pathlib import Path
import uvicorn

# Templates için Jinja2Templates kullan
BASE_DIR = Path(__file__).parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app = FastAPI(title="Kitap Yönetimi API", version="1.0.0")

# Kitap verileri
books = [
    {"id": 1, "title": "title one", "author": "author one", "category": "novel"},
    {"id": 2, "title": "title two", "author": "author two", "category": "physics"},
    {"id": 3, "title": "title three", "author": "author one", "category": "math"},
    {"id": 4, "title": "title four", "author": "author two", "category": "novel"},
    {"id": 5, "title": "title five", "author": "author one", "category": "novel"},
]

class Book(BaseModel):
    title: str
    author: str
    category: str

# Ana sayfa - HTML template
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "books": books})

# Tüm kitapları getir
@app.get("/books/")
async def get_all_books():
    return {"books": books, "total": len(books)}

# Kitap ara
@app.get("/books/search")
async def search_books(q: str):
    if not q:
        return {"books": books, "total": len(books)}
    
    search_term = q.lower()
    found_books = []
    
    for book in books:
        if (search_term in book["title"].lower() or 
            search_term in book["author"].lower() or
            search_term in book["category"].lower()):
            found_books.append(book)
    
    return {"books": found_books, "total": len(found_books)}

# Yeni kitap ekle
@app.post("/books/")
async def add_book(book: Book):
    new_id = max([b["id"] for b in books]) + 1 if books else 1
    new_book = {"id": new_id, **book.dict()}
    books.append(new_book)
    return {"message": "Kitap başarıyla eklendi", "book": new_book}

# Kitap sil
@app.delete("/books/{book_id}")
async def delete_book(book_id: int):
    for i, book in enumerate(books):
        if book["id"] == book_id:
            deleted_book = books.pop(i)
            return {"message": "Kitap silindi", "deleted_book": deleted_book}
    return {"message": "Kitap bulunamadı"}

# Eski API endpoint'leri (geriye uyumluluk için)
@app.get("/okusana")
async def read_all():
    return books

@app.get("/okusana/title/{path_parameter}")
async def path_param(path_parameter: str):
    for kitap in books:
        if kitap.get("title").casefold() == path_parameter.casefold():
            return kitap
    return {"message": "kitap bulunamadı"}

@app.get("/okusana/author/{author_name}")
async def author_search(author_name: str):
    for kitap in books:
        if kitap.get("author").casefold() == author_name.casefold():
            return kitap
    return {"message": "yazar bulunamadı"}

@app.get("/okusana/category/{category_name}")
async def category_search(category_name: str):
    for kitap in books:
        if kitap.get("category").casefold() == category_name.casefold():
            return kitap
    return {"category": "kategori bulunamadı"}

@app.get("/okusana/")
async def query_category_list(category: str):
    category_of_book = []
    for kitap in books:
        if kitap.get("category").casefold() == category.casefold():
            category_of_book.append(kitap)
    return category_of_book

@app.get("/okusana/{author_name}")
async def path_with_query_param(author_name: str, category_name: str):
    books_to_return = []
    for kitap in books:
        if (kitap.get("author").casefold() == author_name.casefold() and 
            kitap.get("category").casefold() == category_name.casefold()):
            books_to_return.append(kitap)
    return books_to_return

@app.post("/okusana/add_book")
async def add_book_with_post(new_book: Book):
    new_id = max([b["id"] for b in books]) + 1 if books else 1
    book_dict = {"id": new_id, **new_book.dict()}
    books.append(book_dict)
    return {"message": "kitap eklendi", "book": book_dict}

@app.put("/okusana/update_book")
async def update_book_with_put(updated_book: Book):
    for i in range(len(books)):
        if books[i]["title"].casefold() == updated_book.title.casefold():
            book_dict = {"id": books[i]["id"], **updated_book.dict()}
            books[i] = book_dict
            return {"message": "kitap güncellendi", "book": book_dict}
    return {"message": "kitap bulunamadı"}

@app.delete("/okusana/delete_book/{book_title}")
async def delete_book_with_del(book_title: str):
    for i in range(len(books)):
        if books[i]["title"].casefold() == book_title.casefold():
            deleted_book = books.pop(i)
            return {"message": "kitap silindi", "deleted": deleted_book}
    return {"message": "kitap bulunamadı"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)