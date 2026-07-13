"""Tests des endpoints tickets (cas nominaux et cas d'erreur)."""


def test_health(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


# ---------- POST /tickets/ ----------


def test_create_ticket(client):
    response = client.post(
        "/tickets/",
        json={"title": "Bug login", "description": "plante"},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Bug login"
    assert body["id"] == 1
    assert body["status"] == "open"
    assert "created_at" in body


def test_create_ticket_missing_title(client):
    response = client.post("/tickets/", json={"description": "sans titre"})
    assert response.status_code == 422


# ---------- GET /tickets/ ----------


def test_list_tickets_empty(client):
    response = client.get("/tickets/")
    assert response.status_code == 200
    assert response.json() == []


def test_list_tickets(client, sample_ticket):
    response = client.get("/tickets/")
    assert response.status_code == 200
    tickets = response.json()
    assert len(tickets) == 1
    assert tickets[0]["title"] == "Bug login"


# ---------- GET /tickets/{id} ----------


def test_get_ticket(client, sample_ticket):
    ticket_id = sample_ticket["id"]
    response = client.get(f"/tickets/{ticket_id}")
    assert response.status_code == 200
    assert response.json()["id"] == ticket_id


def test_get_ticket_not_found(client):
    response = client.get("/tickets/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Ticket not found"


# ---------- PUT /tickets/{id} ----------


def test_update_ticket(client, sample_ticket):
    ticket_id = sample_ticket["id"]
    response = client.put(
        f"/tickets/{ticket_id}",
        json={
            "title": "Corrige",
            "description": "resolu",
            "status": "stalled",
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["title"] == "Corrige"
    assert body["status"] == "stalled"
    # created_at ne doit pas changer lors d'une mise à jour.
    assert body["created_at"] == sample_ticket["created_at"]


def test_update_ticket_invalid_status(client, sample_ticket):
    ticket_id = sample_ticket["id"]
    response = client.put(
        f"/tickets/{ticket_id}",
        json={"title": "x", "description": "y", "status": "banane"},
    )
    assert response.status_code == 422


def test_update_ticket_not_found(client):
    response = client.put(
        "/tickets/999",
        json={"title": "x", "description": "y", "status": "open"},
    )
    assert response.status_code == 404


# ---------- PATCH /tickets/{id}/close ----------


def test_close_ticket(client, sample_ticket):
    ticket_id = sample_ticket["id"]
    response = client.patch(f"/tickets/{ticket_id}/close")
    assert response.status_code == 200
    assert response.json()["status"] == "closed"


def test_close_ticket_idempotent(client, sample_ticket):
    ticket_id = sample_ticket["id"]
    client.patch(f"/tickets/{ticket_id}/close")
    response = client.patch(f"/tickets/{ticket_id}/close")
    assert response.status_code == 200
    assert response.json()["status"] == "closed"


def test_close_ticket_not_found(client):
    response = client.patch("/tickets/999/close")
    assert response.status_code == 404
