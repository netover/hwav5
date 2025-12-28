"""Tests para Teams Webhook API."""
import pytest
from fastapi.testclient import TestClient

def test_webhook_endpoint_without_auth(client):
    """Testa endpoint sem auth - deve retornar 401."""
    response = client.post("/api/teams/webhook", json={})
    assert response.status_code == 401

def test_webhook_health(client):
    """Testa health check."""
    response = client.get("/api/teams/webhook/health")
    assert response.status_code == 200
