from fastapi.testclient import TestClient

from erp.app.main import app, models, engine
from erp.app.database import Base

client = TestClient(app)


def setup_module():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_full_order_flow():
    # create product
    resp = client.post(
        "/inventory/products",
        json={"name": "Test", "sku": "T1", "price": 10.0, "quantity": 100},
    )
    assert resp.status_code == 200
    product_id = resp.json()["id"]

    # create order
    order_payload = {"customer_name": "Alice", "lines": [{"product_id": product_id, "quantity": 2}]}
    resp = client.post("/sales/orders", json=order_payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["total"] == 20.0

    # check inventory
    resp = client.get("/inventory/products")
    qty = resp.json()[0]["quantity"]
    assert qty == 98

    # check journal entry
    resp = client.get("/accounting/journals")
    assert len(resp.json()) == 1
    assert resp.json()[0]["amount"] == 20.0
