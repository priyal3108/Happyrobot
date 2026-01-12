from fastapi import FastAPI

app = FastAPI()

@app.post("/verify")
def verify_carrier(data: dict):
    return {
        "status": "verified",
        "company_name": "ACME Logistics",
    }

@app.post("/search_loads")
def search_loads(data: dict):
    return {
        "load_id": "PRI",
        "origin": "Kansas",
        "destination": "NYC",
        "pickup_datetime": "1/12/26 at 10:00",
        "delivery_datetime": "1/15/26 at 13:00",
        "equipment_type": "ABC",
        "loadboard_rate": 123,
        "notes": "No",
        "weight": "1000 lbs",
        "commodity_type": "Metals",
        "num_of_pieces": "100",
        "miles": "900",
        "dimensions": "50x50x50"
    }
