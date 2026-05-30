import io
import pandas as pd

def export_to_excel_buffer(resultados: dict) -> io.BytesIO:
    buffer = io.BytesIO()
    
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        resultados["conciliados"].to_excel(writer, sheet_name="Conciliados", index=False)
        resultados["razao_pendentes"].to_excel(writer, sheet_name="Razao_Pendentes", index=False)
        resultados["extrato_pendentes"].to_excel(writer, sheet_name="Extrato_Pendentes", index=False)
        
        # Se a IA gerou um relatório, criamos uma aba só para ele!
        if resultados.get("llm_report"):
            # Colocamos o texto inteiro em uma única célula larga para leitura
            df_ia = pd.DataFrame([{"Relatório Gemini IA": resultados["llm_report"]}])
            df_ia.to_excel(writer, sheet_name="Analise_IA", index=False)
            
    buffer.seek(0)
    return buffer