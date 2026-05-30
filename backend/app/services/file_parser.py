import io
import pandas as pd
from fastapi import UploadFile, HTTPException

async def parse_excel_or_csv(file: UploadFile) -> pd.DataFrame:
    """
    Lê o conteúdo binário do arquivo na memória e converte para um DataFrame Pandas.
    """
    conteudo = await file.read()
    buffer = io.BytesIO(conteudo)
    
    try:
        if file.filename.endswith('.csv'):
            # Lemos o CSV (supondo separador padrão de vírgula ou ponto-e-vírgula)
            df = pd.read_csv(buffer, sep=None, engine='python')
        else:
            # Lemos o Excel
            df = pd.read_excel(buffer)
        return df
    except Exception as e:
        raise HTTPException(
            status_code=400, 
            detail=f"Erro ao processar o arquivo {file.filename}: {str(e)}"
        )

def validate_columns(df: pd.DataFrame, required_columns: list, file_type: str):
    """
    Verifica se todas as colunas obrigatórias estão presentes no DataFrame.
    """
    colunas_presentes = df.columns.tolist()
    colunas_faltantes = [col for col in required_columns if col not in colunas_presentes]
    
    if colunas_faltantes:
        raise HTTPException(
            status_code=400,
            detail=f"O arquivo de {file_type} não possui as colunas obrigatórias: {colunas_faltantes}. Colunas encontradas: {colunas_presentes}"
        )