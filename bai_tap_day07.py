from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

class BookCreate(BaseModel):
    ten_sach : str = Field(..., min_length= 5)
    tac_gia : str = Field(..., min_length= 5)
    nam_xuat_ban : int = Field(..., ge= 1000)
    so_luong : int = Field(..., gt= 0)

class BookResponse(BookCreate):
    id : int

library = [
    {
        "id": 1,
        "ten_sach": "Nhà Giả Kim",
        "tac_gia": "Paulo Coelho",
        "nam_xuat_ban": 1988,
        "so_luong": 5,
    },
    {
        "id": 2,
        "ten_sach": "Harry Potter",
        "tac_gia": "Joanne Rowling",
        "nam_xuat_ban": 1997,
        "so_luong": 10,
    },
]

@app.get("/api/v1/books", status_code= status.HTTP_200_OK, tags= ["Books"])
def get_all_book():
    if not library:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "No Book Avalable!"
        )
    return library

@app.get("/api/v1/books/{book_id}", status_code= status.HTTP_200_OK, tags= ["Books"])
def get_book_by_id(book_id : int):
    if not library:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "No Book Avalable!"
        )
    for book in library:
        if book_id == book.get("id"):
            return book
    else:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= f"Không tìm thấy sách với id: {book_id}"
        )

@app.post("/api/v1/books", status_code= status.HTTP_201_CREATED, tags= ["Books"])
def add_book(book : BookCreate):
    book_id = max(library, key= lambda x: x['id'])['id'] + 1

    new_book = {
        "id": book_id,
        "ten_sach": book.ten_sach,
        "tac_gia": book.tac_gia,
        "nam_xuat_ban": book.nam_xuat_ban,
        "so_luong": book.so_luong
    }

    library.append(new_book)
    return new_book

def search_book_by_id(id):
    for index, book in enumerate(library):
        if id == book.get("id"):
            return index
    else:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= f"Không tìm thấy sách với id: {id}"
        )

@app.put("/api/v1/books/{book_id}", status_code= status.HTTP_200_OK, tags= ["Books"])
def update_book_by_id(book_id : int, book : BookCreate):
    found_book = search_book_by_id(book_id)

    library[found_book]['ten_sach'] = book.ten_sach
    library[found_book]['tac_gia'] = book.tac_gia
    library[found_book]['nam_xuat_ban'] = book.nam_xuat_ban
    library[found_book]['so_luong'] = book.so_luong

    return {
        "status_code" : status.HTTP_200_OK,
        "message" : "Cập nhật thành công!",
        "data" : library[found_book] 
    }    

@app.delete("/api/v1/books/{book_id}", status_code= status.HTTP_200_OK, tags= ["Books"])
def delete_book_by_id(book_id : int):
    found_book = search_book_by_id(book_id)
    library.pop(found_book)
    return {
        "status_code" : status.HTTP_200_OK,
        "message" : "Xóa thành công!"
    }  