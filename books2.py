from fastapi import FastAPI, Body, HTTPException, Path, status, Response, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path as SysPath

app = FastAPI()

# Templates setup
BASE_DIR = SysPath(__file__).parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


class Book:
    id: int
    title: str
    author: str
    descriptiom: str
    rating: int

    def __init__(self, id, title, author, description, rating):
        self.id = id
        self.title = title
        self.author = author
        self.descriptiom = description
        self.rating = rating


BOOKS = [
    Book(1, "Computer scinece pro", "codingwithnihat", "A very nice book!", 5),
    Book(2, "Be fast with fastapi", "codingwithnihat", "A great book!", 5),
    Book(3, "Master Endpoint", "codingwithnihat", "A awesome book!!", 5),
    Book(4, "HP1", "Author1", "Book description", 2),
    Book(5, "HP2", "Author2", "Book description", 3),
    Book(6, "HP3", "Author3", "Book description", 1),
]


def _find_book_index_by_id(book_id: int) -> int:
    for idx, book in enumerate(BOOKS):
        if book.id == book_id:
            return idx
    return -1


def _ensure_book_payload(data: dict):
    required_fields = ["id", "title", "author", "description", "rating"]
    missing = [f for f in required_fields if f not in data]
    if missing:
        raise HTTPException(status_code=400, detail=f"Eksik alanlar: {', '.join(missing)}")
    # Basit tip/doğrulama örnekleri
    try:
        data["id"] = int(data["id"])
        data["rating"] = int(data["rating"])
    except ValueError:
        raise HTTPException(status_code=400, detail="id ve rating sayısal olmalı")
    if not (0 <= data["rating"] <= 5):
        raise HTTPException(status_code=400, detail="rating 0-5 arasında olmalı")
    if not str(data["title"]).strip():
        raise HTTPException(status_code=400, detail="title boş olamaz")
    return data


# UI homepage
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("books2.html", {"request": request})


@app.get("/books")
async def read_all_books():
    # Nesneleri JSON için sözlüğe çevir
    return [b.__dict__ for b in BOOKS]


@app.get("/books/{book_id}")
async def read_book(book_id: int = Path(..., ge=1, description="Kitap ID")):
    idx = _find_book_index_by_id(book_id)
    if idx == -1:
        raise HTTPException(status_code=404, detail="Kitap bulunamadı")
    return BOOKS[idx].__dict__


@app.post("/create_book", status_code=status.HTTP_201_CREATED)
async def create_book(book_request = Body(...)):
    if not isinstance(book_request, dict):
        raise HTTPException(status_code=400, detail="Geçersiz gövde. JSON bekleniyor")

    data = _ensure_book_payload(book_request)

    if _find_book_index_by_id(data["id"]) != -1:
        raise HTTPException(status_code=409, detail="Bu ID ile zaten kitap var")

    new_book = Book(
        id=data["id"],
        title=data["title"],
        author=data["author"],
        description=data["description"],
        rating=data["rating"],
    )
    BOOKS.append(new_book)
    return {"message": "Kitap eklendi", "book": new_book.__dict__}


@app.put("/books/{book_id}", status_code=status.HTTP_200_OK)
async def replace_book(book_id: int = Path(..., ge=1), book_request = Body(...)):
    if not isinstance(book_request, dict):
        raise HTTPException(status_code=400, detail="Geçersiz gövde. JSON bekleniyor")

    idx = _find_book_index_by_id(book_id)
    if idx == -1:
        raise HTTPException(status_code=404, detail="Güncellenecek kitap bulunamadı")

    data = _ensure_book_payload(book_request)
    # ID tutarlılığı: path ile body farklıysa 400
    if data["id"] != book_id:
        raise HTTPException(status_code=400, detail="Path ID ve body ID aynı olmalı")

    BOOKS[idx].title = data["title"]
    BOOKS[idx].author = data["author"]
    BOOKS[idx].descriptiom = data["description"]
    BOOKS[idx].rating = data["rating"]

    return {"message": "Kitap değiştirildi", "book": BOOKS[idx].__dict__}


@app.patch("/books/{book_id}", status_code=status.HTTP_200_OK)
async def patch_book(book_id: int = Path(..., ge=1), updates = Body(...)):
    if not isinstance(updates, dict):
        raise HTTPException(status_code=400, detail="Geçersiz gövde. JSON bekleniyor")

    idx = _find_book_index_by_id(book_id)
    if idx == -1:
        raise HTTPException(status_code=404, detail="Güncellenecek kitap bulunamadı")

    allowed = {"title", "author", "description", "rating"}
    unknown = [k for k in updates.keys() if k not in allowed]
    if unknown:
        raise HTTPException(status_code=400, detail=f"Bilinmeyen alanlar: {', '.join(unknown)}")

    if "title" in updates and not str(updates["title"]).strip():
        raise HTTPException(status_code=400, detail="title boş olamaz")

    if "rating" in updates:
        try:
            r_val = int(updates["rating"])
        except ValueError:
            raise HTTPException(status_code=400, detail="rating sayısal olmalı")
        if not (0 <= r_val <= 5):
            raise HTTPException(status_code=400, detail="rating 0-5 arasında olmalı")
        BOOKS[idx].rating = r_val

    if "title" in updates:
        BOOKS[idx].title = updates["title"]
    if "author" in updates:
        BOOKS[idx].author = updates["author"]
    if "description" in updates:
        BOOKS[idx].descriptiom = updates["description"]

    return {"message": "Kitap güncellendi", "book": BOOKS[idx].__dict__}


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(..., ge=1)):
    idx = _find_book_index_by_id(book_id)
    if idx == -1:
        raise HTTPException(status_code=404, detail="Silinecek kitap bulunamadı")
    BOOKS.pop(idx)
    # 204 No Content: gövde döndürme
    return Response(status_code=status.HTTP_204_NO_CONTENT)
