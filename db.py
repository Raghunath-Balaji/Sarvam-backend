import os
import json
import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime, timezone

#firebase init
def init_firebase():

    if not firebase_admin._apps:
        try:
            key_path = os.environ.get("FIREBASE_KEY_PATH", "serviceAccountKey.json")
            cred = credentials.Certificate(key_path)
            firebase_admin.initialize_app(cred)
            print("Firebase initialized successfully")
        except Exception as e:
            print(f"Failed to initialize Firebase: {str(e)}")

init_firebase()
db = firestore.client()

#the main logic for grocery store CRUD operations

#the main collection reference
GROCERY_COLLECTION_REF = db.collection('common_content').document('global').collection('grocery_list')

def create_grocery_entry(user: str, title: str, content: list) -> dict:
    timestamp = datetime.now(timezone.utc).isoformat()
    document_data = {
        "user": user,
        "title": title,
        "content": content,
        "status": "yet to buy",
        "timestamp": timestamp
    }
    doc_ref = GROCERY_COLLECTION_REF.document()
    doc_ref.set(document_data)
    return {**document_data, "id": doc_ref.id}

def get_all_grocery_entries() -> list:
    docs = GROCERY_COLLECTION_REF.stream()
    entries = []
    for doc in docs:
        doc_data = doc.to_dict()
        doc_data["id"] = doc.id
        entries.append(doc_data)
    entries.sort(key=lambda x: x.get("timestamp", ""), reverse=True)
    return entries

def delete_grocery_entry(doc_id: str) -> dict:
    doc_ref = GROCERY_COLLECTION_REF.document(doc_id)
    doc_ref.delete()
    return {"deleted_id": doc_id}