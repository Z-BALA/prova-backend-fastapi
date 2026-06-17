import pytest

def test_listar_vazio(client):
    assert client.get("/produtos").json() == []

def test_criar_produto(client):
    r = client.post("/produtos", json={"nome":"Mouse","preco":100})
    assert r.status_code == 201

def test_criar_e_listar(client):
    client.post("/produtos", json={"nome":"Teclado","preco":200})
    assert len(client.get("/produtos").json()) == 1

def test_buscar_por_id(client, produto_existente):
    r = client.get(f"/produtos/{produto_existente['id']}")
    assert r.status_code == 200

def test_buscar_inexistente(client):
    assert client.get("/produtos/999").status_code == 404

def test_deletar_produto(client, produto_existente):
    assert client.delete(f"/produtos/{produto_existente['id']}").status_code == 204

def test_deletar_e_confirmar(client, produto_existente):
    client.delete(f"/produtos/{produto_existente['id']}")
    assert client.get(f"/produtos/{produto_existente['id']}").status_code == 404

def test_deletar_inexistente(client):
    assert client.delete("/produtos/999").status_code == 404

@pytest.mark.parametrize("payload",[
    {"nome":"","preco":10},
    {"nome":"Teste","preco":0},
    {"nome":"Teste","preco":-1}
])
def test_payload_invalido(client, payload):
    assert client.post("/produtos", json=payload).status_code == 422

def test_banco_isolado(client):
    assert len(client.get("/produtos").json()) == 0
