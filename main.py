from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

documents_db = {
    1: {
        "id": 1,
        "title": "Slide Python cơ bản",
        "link": "https://example.com/python-basic",
        "category": "python"
    },
    2: {
        "id": 2,
        "title": "Bài tập HTML CSS",
        "link": "https://example.com/html-css-exercise",
        "category": "frontend"
    }
}

class DocumentUpdate(BaseModel):
    title: str
    link: str
    category: str


# Viết hàm Service:
def update_document_service(document_id: int, payload: DocumentUpdate):
    if document_id not in documents_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Tài liệu học tập không tồn tại")

    documents_db[document_id]["title"] = payload.title
    documents_db[document_id]["link"] = payload.link
    documents_db[document_id]["category"] = payload.category

    return documents_db[document_id]

@app.put("/documents/{document_id}")
def update_documents(document_id: int, payload: DocumentUpdate):
    update_data = update_document_service(document_id, payload)
    return {
        "message": "Cập nhật tài liệu học thành công",
        "data": update_data
    }

# Chức năng 2: Xóa tài liệu học tập
# Viết hàm Service:
def delete_document_service(document_id: int):
    if document_id not in documents_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tài liệu học tập không tồn tại")
    
    deleted_document = documents_db.pop(document_id)
    return deleted_document

@app.delete("/documents/{document_id}")
def delete_document(document_id: int):
    delete_data = delete_document_service(document_id)
    return {
        "message": "Xóa tài liệu học tập thành công",
        "data": delete_data
    }
    
