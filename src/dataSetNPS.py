from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_ROOT / "data" / "raw" / "desafio_nps_fase_1.csv"


def carregar_datasetNPS() -> pd.DataFrame:
    """
    Carrega o dataset principal do Tech Challenge.
    """

    if not DATASET_PATH.is_file():
        raise FileNotFoundError(f"Dataset não encontrado: {DATASET_PATH}")

    return pd.read_csv(DATASET_PATH)


carregar_dataset_nps = carregar_datasetNPS


def gerar_tipos_negocio() -> pd.DataFrame:
    """
    Retorna a classificação analítica das principais
    variáveis de negócio utilizadas no projeto.
    """
    df_nps = carregar_datasetNPS()

    return pd.DataFrame(
        {
            "Variável": [
                "customer_id",
                "order_id",
                "customer_region",
                "repeat_purchase_30d",
                "nps_score"
            ],
            "Tipo Técnico": [
                str(df_nps["customer_id"].dtype),
                str(df_nps["order_id"].dtype),
                str(df_nps["customer_region"].dtype),
                str(df_nps["repeat_purchase_30d"].dtype),
                str(df_nps["nps_score"].dtype),
            ],
            "Interpretação Analítica": [
                "Identificador",
                "Identificador",
                "Categórica Nominal",
                "Categórica Binária",
                "Numérica Contínua"
            ]
        }
    )


def gerar_outliers_iqr(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Identifica possíveis outliers utilizando a
    técnica do Intervalo Interquartil (IQR).
    """

    outliers_resumo = []

    for coluna in df.select_dtypes(
        include="number"
    ).columns:

        q1 = df[coluna].quantile(0.25)
        q3 = df[coluna].quantile(0.75)

        iqr = q3 - q1

        limite_inferior = q1 - 1.5 * iqr
        limite_superior = q3 + 1.5 * iqr

        qtd_outliers = (
            (
                (df[coluna] < limite_inferior)
                | (df[coluna] > limite_superior)
            )
        ).sum()

        outliers_resumo.append(
            {
                "Variável": coluna,
                "Possíveis Outliers": qtd_outliers
            }
        )

    return (
        pd.DataFrame(outliers_resumo)
        .sort_values(
            by="Possíveis Outliers",
            ascending=False
        )
        .reset_index(drop=True)
    )