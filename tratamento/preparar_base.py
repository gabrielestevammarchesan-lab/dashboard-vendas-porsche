"""Prepara a base de vendas para a dashboard.

Uso: python tratamento/preparar_base.py caminho/da/planilha.xlsx

1. Fica só com as colunas sanitizadas (e o sale_id).
2. Descarta nomes de clientes e vendedores: a base vai embutida no HTML, que é público.
3. Converte preço, ano e quilometragem em número; datas INVALID viram vazio.
4. Cria a coluna "linha" (911, 718, Taycan, Macan, Cayenne, Panamera) a partir do modelo.
5. Traduz pagamento e status para português e agrupa os 10 status em 3 situações.
6. Salva dados/base_tratada.csv e embute os dados no index.html.
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent

COLUNAS = {
    "sale_id": "id",
    "SaleDateSanitized": "data",
    "PorscheModelSanitized": "modelo",
    "ModelYearSanitized": "ano_modelo",
    "SalesPriceSanitized": "preco",
    "VehicleMileageSanitized": "milhas",
    "PayMethodSanitized": "pagamento",
    "CitySanitized": "cidade",
    "StateSanitized": "estado",
    "DeliveryStatusSanitized": "status",
}

PAGAMENTO = {
    "Wire Transfer": "Transferência bancária (wire)",
    "Bank Transfer": "Transferência bancária",
    "ACH Payment": "Transferência ACH",
    "Credit Card": "Cartão de crédito",
    "Debit Card": "Cartão de débito",
    "Cash": "Dinheiro",
    "Financing": "Financiamento",
    "Lease": "Leasing",
    "Crypto Payment": "Criptomoeda",
}
CREDITO = {"Financiamento", "Leasing"}

STATUS = {
    "Delivered": ("Entregue", "Entregue"),
    "Cancelled": ("Cancelada", "Cancelada"),
    "Pending": ("Pendente", "Em andamento"),
    "Pending Approval": ("Aguardando aprovação", "Em andamento"),
    "Pending Review": ("Em análise", "Em andamento"),
    "Awaiting Review": ("Em análise", "Em andamento"),
    "Awaiting Delivery": ("Aguardando entrega", "Em andamento"),
    "Awaiting Pickup": ("Aguardando retirada", "Em andamento"),
    "Shipped": ("Enviada", "Em andamento"),
    "In Transit": ("Em trânsito", "Em andamento"),
}


def linha_do_modelo(modelo: str) -> str:
    primeira = modelo.split()[0]
    return primeira if primeira in {"911", "718", "Taycan", "Macan", "Cayenne", "Panamera"} else "Outros"


def preparar(planilha: Path) -> pd.DataFrame:
    bruto = pd.read_excel(planilha, dtype=str)
    df = bruto[list(COLUNAS)].rename(columns=COLUNAS)

    df["id"] = df["id"].astype(int)
    df["data"] = pd.to_datetime(df["data"].where(df["data"] != "INVALID"), format="%Y-%m-%d", errors="coerce")
    df["preco"] = pd.to_numeric(df["preco"]).round(2)
    df["ano_modelo"] = pd.to_numeric(df["ano_modelo"]).astype(int)
    df["milhas"] = pd.to_numeric(df["milhas"]).astype(int)

    df["linha"] = df["modelo"].map(linha_do_modelo)
    df["pagamento"] = df["pagamento"].map(PAGAMENTO)
    df["credito"] = df["pagamento"].isin(CREDITO)
    df["situacao"] = df["status"].map(lambda s: STATUS[s][1])
    df["status"] = df["status"].map(lambda s: STATUS[s][0])

    faltando = df[["pagamento", "status"]].isna().sum()
    if faltando.any():
        raise ValueError(f"Valores sem tradução: {faltando.to_dict()}")
    return df.sort_values("id").reset_index(drop=True)


def main():
    planilha = Path(sys.argv[1])
    df = preparar(planilha)

    (RAIZ / "dados").mkdir(exist_ok=True)
    df.assign(data=df["data"].dt.strftime("%Y-%m-%d")).to_csv(RAIZ / "dados" / "base_tratada.csv", index=False, encoding="utf-8")

    registros = df.assign(data=df["data"].dt.strftime("%Y-%m-%d")).replace({float("nan"): None}).to_dict("records")
    for r in registros:
        if pd.isna(r["data"]):
            r["data"] = None
    dados_js = json.dumps(registros, ensure_ascii=False, separators=(",", ":"))

    html = (RAIZ / "index.html").read_text(encoding="utf-8")
    novo = re.sub(r"(/\*DADOS_INICIO\*/).*?(/\*DADOS_FIM\*/)", lambda m: m.group(1) + dados_js + m.group(2), html, flags=re.S)
    (RAIZ / "index.html").write_text(novo, encoding="utf-8")

    print(f"{len(df)} vendas | {df['data'].isna().sum()} sem data válida | receita US$ {df['preco'].sum():,.2f}")
    print("Linhas:", df["linha"].value_counts().to_dict())
    print("Situação:", df["situacao"].value_counts().to_dict())


if __name__ == "__main__":
    main()
