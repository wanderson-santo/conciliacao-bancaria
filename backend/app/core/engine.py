import pandas as pd
import numpy as np
from itertools import combinations
from collections import defaultdict

# ==============================
# CONFIGURAÇÕES (No futuro podem vir do front-end)
# ==============================
TOL = 0.01
JANELA_DIAS = 5
MAX_COMBINACOES = 8

# ==============================
# FUNÇÕES AUXILIARES E MATEMÁTICAS (Tarefas 3.2 e 3.3)
# ==============================

def arredondar(v):
    """Arredonda para centavos para evitar ruído de float na chave do dicionário."""
    return round(float(v), 2)

def subset_sum_limitado(valores: np.ndarray, target: float, max_r: int = MAX_COMBINACOES):
    """
    Retorna lista de índices posicionais dentro de `valores` cuja soma ≈ target.
    Usa early-exit e poda por soma máxima possível para cada tamanho r.
    """
    n = len(valores)
    max_r = min(n, max_r)

    # Ordena decrescente para poda mais eficiente
    ordem = np.argsort(valores)[::-1]
    vals_ord = valores[ordem]

    for r in range(2, max_r + 1):
        # Poda: se a maior soma possível com r elementos < target -> impossível
        if vals_ord[:r].sum() + TOL < target:
            break
        for combo in combinations(range(n), r):
            soma = sum(valores[i] for i in combo)
            if abs(soma - target) <= TOL:
                return list(combo)
    return None

# ==============================
# PRÉ-PROCESSAMENTO (Tarefa 3.1)
# ==============================

def preparar_dados(df_extrato: pd.DataFrame, df_razao: pd.DataFrame):
    """
    Recebe os DataFrames crus da API, normaliza tipos, remove nulos
    e cria o índice hash de O(1) para o extrato.
    """
    # 1. Normalização do Razão
    df_razao["Data Lancto"] = pd.to_datetime(df_razao["Data Lancto"], errors="coerce")
    df_razao["Valor"] = pd.to_numeric(df_razao["Valor"], errors="coerce")
    df_razao = df_razao.dropna(subset=["Data Lancto", "Valor"]).reset_index(drop=True)

    # 2. Normalização do Extrato
    df_extrato["Data"] = pd.to_datetime(df_extrato["Data"], errors="coerce")
    df_extrato["Valor"] = pd.to_numeric(df_extrato["Valor"], errors="coerce")
    df_extrato = df_extrato.dropna(subset=["Data", "Valor"]).reset_index(drop=True)

    # 3. Colunas auxiliares do Extrato
    df_extrato["abs_valor"] = df_extrato["Valor"].abs()
    df_extrato["usado"] = False

    # 4. Construção do Índice Hash
    indice_valor: dict[float, list[int]] = defaultdict(list)
    for i, row in df_extrato.iterrows():
        indice_valor[arredondar(row["abs_valor"])].append(i)

    return df_extrato, df_razao, indice_valor

# ==============================
# MOTOR DE CONCILIAÇÃO PRINCIPAL (Tarefas 3.4 e 3.5)
# ==============================

def executar_conciliacao(df_extrato: pd.DataFrame, df_razao: pd.DataFrame, indice_valor: dict) -> dict:
    """
    Executa a lógica central de cruzamento de dados.
    Retorna um dicionário com os três DataFrames de saída.
    """
    resultados = []
    razao_concil = np.zeros(len(df_razao), dtype=bool)

    # Converte datas para array numpy de timestamps (comparação vetorial rápida)
    ext_datas = df_extrato["Data"].values
    ext_valores = df_extrato["abs_valor"].values
    janela_ns = np.timedelta64(JANELA_DIAS, 'D')

    for idx in range(len(df_razao)):
        r = df_razao.iloc[idx]
        valor_razao = abs(r["Valor"])
        data_razao = r["Data Lancto"]
        data_np = np.datetime64(data_razao)

        # ------------------------------------------------------------------
        # PASSO 1 — Filtro vetorial por janela de data
        # ------------------------------------------------------------------
        mask_data = np.abs(ext_datas - data_np) <= janela_ns
        mask_livre = ~df_extrato["usado"].values
        mask_base = mask_data & mask_livre

        # ------------------------------------------------------------------
        # PASSO 2 — Tentativa de match 1-para-1 via hash (O(1))
        # ------------------------------------------------------------------
        chave = arredondar(valor_razao)
        match_idx = None

        if chave in indice_valor:
            for ei in indice_valor[chave]:
                if mask_base[ei]:
                    match_idx = [ei]
                    break

        # ------------------------------------------------------------------
        # PASSO 3 — Fallback: subset sum nos candidatos filtrados
        # ------------------------------------------------------------------
        if match_idx is None:
            mask_valor = ext_valores <= valor_razao + TOL
            mask_cands = mask_base & mask_valor
            cand_indices = np.where(mask_cands)[0]

            if len(cand_indices) == 0:
                continue

            # Limita candidatos para performance (os mais próximos em data)
            if len(cand_indices) > 50:
                diffs = np.abs(ext_datas[cand_indices] - data_np)
                cand_indices = cand_indices[np.argsort(diffs)[:50]]

            cand_valores = ext_valores[cand_indices]
            combo = subset_sum_limitado(cand_valores, valor_razao)

            if combo is None:
                continue

            match_idx = [cand_indices[i] for i in combo]

        # ------------------------------------------------------------------
        # PASSO 4 — Registrar conciliação e atualizar hash
        # ------------------------------------------------------------------
        match = df_extrato.loc[match_idx]
        df_extrato.loc[match_idx, "usado"] = True

        for ei in match_idx:
            chave_ei = arredondar(ext_valores[ei])
            if chave_ei in indice_valor:
                try:
                    indice_valor[chave_ei].remove(ei)
                except ValueError:
                    pass

        razao_concil[idx] = True

        resultados.append({
            "Linha_Razao": idx + 2,
            "Data_Razao": r["Data Lancto"],
            "Valor_Razao": r["Valor"],
            "Data_Min_Extrato": match["Data"].min(),
            "Data_Max_Extrato": match["Data"].max(),
            "Qtd_Lancamentos": len(match),
            "Soma_Extrato": match["Valor"].sum(),
            "Diferenca": r["Valor"] - match["Valor"].sum(),
            "Status": "Conciliado"
        })

    # ==============================
    # CRIAR DATAFRAMES FINAIS (Tarefa 3.5)
    # ==============================
    df_conciliados = pd.DataFrame(resultados)
    
    razao_pendente = df_razao[~razao_concil].copy()
    razao_pendente["Status"] = "Pendente"

    extrato_pendente = df_extrato[~df_extrato["usado"]].copy()
    extrato_pendente["Status"] = "Pendente"
    
    # Remove colunas auxiliares antes de devolver
    extrato_pendente.drop(columns=["abs_valor", "usado"], inplace=True, errors="ignore")

    return {
        "conciliados": df_conciliados,
        "razao_pendentes": razao_pendente,
        "extrato_pendentes": extrato_pendente
    }