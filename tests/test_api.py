from fastapi.testclient import TestClient
from app.main import app

# Cria um cliente de teste que simula um navegador/postman batendo na nossa API
client = TestClient(app)

def test_health_check():
    """Garante que o servidor está respondendo corretamente."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "online",
        "message": "Servidor de Conciliação rodando com sucesso!"
    }

def test_upload_sem_arquivos():
    """Garante que a API bloqueia requisições sem os arquivos obrigatórios."""
    response = client.post("/api/v1/conciliation/upload")
    assert response.status_code == 422 # 422 Unprocessable Entity (Falta de parâmetros)

def test_upload_extensoes_invalidas():
    """Garante que a API recusa arquivos que não sejam Excel ou CSV."""
    # Simulando o envio de dois arquivos de texto (.txt)
    files = {
        "extrato": ("extrato.txt", b"conteudo falso", "text/plain"),
        "razao": ("razao.txt", b"conteudo falso", "text/plain")
    }
    response = client.post("/api/v1/conciliation/upload", files=files)
    
    assert response.status_code == 400
    assert response.json()["detail"] == "Os arquivos devem ser .xlsx ou .csv"