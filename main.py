from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from fastapi import HTTPException
from bson import ObjectId
import db  # наш db.py с Mongo
from fastapi.responses import JSONResponse

app = FastAPI(
    title="Seacargos FastAPI backend",
    description="Учебный backend на FastAPI",
    version="0.1.0",
)

templates = Jinja2Templates(directory="templates")


class RawShipmentsText(BaseModel):
    content: str


def parse_shipments_text(text: str) -> list[dict]:
    """
    Ожидаемый формат строк:
    ID;Origin;Destination;Status
    """
    shipment = []

    for line in text.strip().split('\n'):
        line = line.strip()
        if not line:
            continue

        parts = [p.strip() for p in line.split(';')]

        if len(parts) != 4:
            print(f'Пропускаю строку (не 4 элемента) : {line}')
            continue

        shipment_id, origin, destination, status = parts

        shipment.append(
            {
                "shipment_id": shipment_id,
                "origin": origin,
                "destination": destination,
                "status": status,
            }
        )

    return shipment


def serialize_shipment(doc: dict) -> dict:
    return {
        "id": str(doc.get("_id", "")),
        "shipment_id": doc.get("shipment_id"),
        "origin": doc.get("origin"),
        "destination": doc.get("destination"),
        "status": doc.get("status"),
    }


@app.get("/ping")
def ping():
    return {"message": "pong"}


@app.post("/etl/import-shipments")
def etl_import_shipments(payload: RawShipmentsText):
    shipment = parse_shipments_text(payload.content)
    if not shipment:
        return {"inserted": 0, "detail": "Нет валидных строк для импорта"}

    result = db.shipments_collection.insert_many(shipment)
    
    return {
        "inserted": len(result.inserted_ids),
        "detail": "Импорт завершён",
    }


@app.get("/shipments-from-db")
def get_shipments_from_db(limit: int = 20):
    cursor = db.shipments_collection.find().limit(limit)
    docs = list(cursor)
    return [serialize_shipment(doc) for doc in docs]


# === HTML "сайт" ===
@app.get("/", response_class=HTMLResponse)
def index(request: Request, limit: int = 20):
    cursor = db.shipments_collection.find().limit(limit)
    docs = list(cursor)
    shipment = [serialize_shipment(doc) for doc in docs]

    print('DEBUG shipments count:', len(shipment))
    if shipment:
        print('DEBUG first shipments:', shipment[0])

    return templates.TemplateResponse(
        "shipments_list.html",
        {
            "request": request,
            "shipments": shipment,
        },
    )

@app.delete('/delete-shipment/{doc_id}')
def delete_shipment(doc_id: str):
    if not ObjectId.is_valid(doc_id):
        raise HTTPException(status_code=400, detail='Invalid ID format')
    
    result = db.shipments_collection.delete_one({'_id' : ObjectId(doc_id)})

    if result.deleted_count == 0:
        raise HTTPException(status_code=400, detail='Shipment not found')
    
    return {'status' : 'ok', 'delete' : doc_id}