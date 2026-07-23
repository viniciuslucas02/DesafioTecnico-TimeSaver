import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_login_invalido(client):
    response = client.post('/login', data={
        'username': 'usuario_inexistente',
        'password': 'senha_errada'
    })
    
    assert response.status_code == 200
    
    assert 'Usuário ou senha inválidos' in response.text

def test_protecao_rota_agenda(client):
    response = client.get('/agenda')
    
    assert response.status_code == 302
    assert '/login' in response.headers['Location']

def test_api_mock_funcionamento(client):
    response = client.get('/api/agendamentos')
    
    assert response.status_code == 200
    assert response.is_json
    
    dados = response.get_json()
    assert isinstance(dados, list)