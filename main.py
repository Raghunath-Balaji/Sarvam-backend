from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import db
import uvicorn

app = FastAPI(title="Sarvam Backend API")

# Setup CORS to allow cross-origin requests from the Expo app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Schema for grocery request validation
class GroceryListPayload(BaseModel):
    user: str
    title: Optional[str] = ""
    content: List[str]

# Adds a new grocery list entry to Firestore
@app.post("/api/grocery")
def add_grocery_list(payload: GroceryListPayload):
    try:
        result = db.create_grocery_entry(
            user=payload.user,
            title=payload.title,
            content=payload.content
        )
        return {"status": "success", "data": result}
    except Exception as e:
        print(f"POST CRASH REASON: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Retrieves all grocery lists sorted by timestamp
@app.get("/api/grocery")
def fetch_grocery_lists():
    try:
        result = db.get_all_grocery_entries()
        return {"status": "success", "data": result}
    except Exception as e:
        print(f"GET CRASH REASON: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Deletes a specific grocery document by ID
@app.delete("/api/grocery/{doc_id}")
def remove_grocery_list(doc_id: str):
    try:
        result = db.delete_grocery_entry(doc_id)
        return {"status": "success", "data": result}
    except Exception as e:
        print(f"DELETE CRASH REASON: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=10080, reload=True)