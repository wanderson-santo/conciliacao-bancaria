from pydantic import BaseModel, Field
from typing import Optional

# ==========================================
# SCHEMAS DE CONCILIAÇÃO
# ==========================================
class UploadResponse(BaseModel):
    message: str = Field(..., example="Arquivos recebidos. Conciliação enviada para processamento.")
    task_id: str = Field(..., example="c7b3d8...-...")
    status: str = Field(..., example="processing")

class TaskStatusResponse(BaseModel):
    task_id: str
    status: str
    download_url: Optional[str] = Field(None, example="/api/v1/conciliation/download/c7b3d8...")
    error: Optional[str] = None

# ==========================================
# SCHEMAS DE ESTATÍSTICAS (BI)
# ==========================================
class VisaoGeralSchema(BaseModel):
    total_arquivos_processados: int
    processamentos_com_sucesso: int
    taxa_sucesso_algoritmo: str

class VolumeDadosSchema(BaseModel):
    total_linhas_lidas: int
    total_linhas_conciliadas: int
    total_pendencias_extrato: int
    total_pendencias_razao: int

class SummaryResponse(BaseModel):
    visao_geral: VisaoGeralSchema
    volume_dados: VolumeDadosSchema