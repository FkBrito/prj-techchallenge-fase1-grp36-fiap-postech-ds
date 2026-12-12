"""
Módulo de profiling e diagnóstico dos dados.

Responsável por gerar indicadores estruturais
e estatísticas descritivas que apoiam a etapa
de Análise Exploratória de Dados (EDA).

Responsabilidades
-----------------
- Classificação analítica de variáveis.
- Identificação de possíveis outliers.
- Geração de visualizações exploratórias.
- Diagnóstico da estrutura dos dados.

Não é responsabilidade deste módulo
-----------------------------------
- Leitura de arquivos.
- Persistência de dados.
- Regras de negócio.
- Engenharia de atributos.

"""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


class NPSProfiling:
    """
    Serviços de análise exploratória e
    caracterização estrutural dos dados.
    """

    @staticmethod
    def get_outliers_iqr(
        df: pd.DataFrame,
    ) -> pd.DataFrame:
        """
        Identifica potenciais outliers utilizando
        o método do Intervalo Interquartil (IQR).

        Parameters
        ----------
        df : pd.DataFrame
            Dataset a ser analisado.

        Returns
        -------
        pd.DataFrame
            Quantidade de possíveis outliers
            por variável numérica.
        """

        results = []

        numeric_columns = (
            df.select_dtypes(
                include="number"
            ).columns
        )

        for column in numeric_columns:

            q1 = df[column].quantile(0.25)
            q3 = df[column].quantile(0.75)

            iqr = q3 - q1

            lower_bound = q1 - (
                1.5 * iqr
            )

            upper_bound = q3 + (
                1.5 * iqr
            )

            outliers_count = (
                (
                    (df[column] < lower_bound)
                    | (
                        df[column]
                        > upper_bound
                    )
                )
            ).sum()

            results.append(
                {
                    "Variável": column,
                    "Possíveis Outliers":
                        int(outliers_count),
                }
            )

        return (
            pd.DataFrame(results)
            .sort_values(
                by="Possíveis Outliers",
                ascending=False,
            )
            .reset_index(drop=True)
        )

    @staticmethod
    def plot_outliers_boxplots(
        df: pd.DataFrame,
        data_dictionary: pd.DataFrame,
    ) -> None:
        """
        Gera boxplots para análise visual de
        possíveis valores atípicos.

        Variáveis classificadas como
        identificadores ou categóricas são
        excluídas da análise.

        Parameters
        ----------
        df : pd.DataFrame
            Dataset de análise.

        data_dictionary : pd.DataFrame
            Dicionário de dados contendo a
            classificação analítica das
            variáveis.
        """

        excluded_variables = (
            data_dictionary.loc[
                data_dictionary[
                    "tipo_analitico"
                ].isin(
                    [
                        "Identificador",
                        "Categórica Binária",
                        "Categórica Nominal",
                        "Variável Alvo",
                    ]
                ),
                "variavel",
            ]
            .tolist()
        )

        quantitative_variables = [
            column
            for column in (
                df.select_dtypes(
                    include="number"
                ).columns
            )
            if column not in excluded_variables
        ]

        for column in quantitative_variables:

            plt.figure(
                figsize=(8, 1.4)
            )

            sns.boxplot(
                x=df[column],
                color="#4C78A8",
            )

            plt.title(
                "Distribuição e "
                f"Possíveis Outliers - "
                f"{column}"
            )

            plt.xlabel(column)

            plt.tight_layout()

            plt.show()
            
    @staticmethod
    def get_variables_with_outliers_from_iqr_deprecated(
        df: pd.DataFrame
    ) -> list[str]:
        """
        Retorna as variáveis que apresentam
        possíveis outliers segundo a análise IQR.
        """

        outliers_df = (
            NPSProfiling.get_outliers_iqr(df)
        )

        return (
            outliers_df
            .query("`Possíveis Outliers` > 0")
            ["Variável"]
            .tolist()
        )
    @staticmethod
    def get_variables_with_outliers_from_iqr(
        df: pd.DataFrame,
        data_dictionary: pd.DataFrame,
    ) -> list[str]:
        """
        Retorna apenas as variáveis quantitativas
        de negócio que apresentam potenciais outliers.

        Variáveis classificadas como identificadores,
        categóricas ou variável alvo são excluídas
        da investigação.
        """

        outliers_df = (
            NPSProfiling.get_outliers_iqr(df)
        )

        excluded_variables = (
            data_dictionary.loc[
                data_dictionary[
                    "tipo_analitico"
                ].isin(
                    [
                        "Identificador",
                        "Categórica Binária",
                        "Categórica Nominal",
                        "Variável Alvo",
                    ]
                ),
                "variavel",
            ]
            .tolist()
        )

        return (
            outliers_df
            .query("`Possíveis Outliers` > 0")
            .loc[
                lambda x: ~x["Variável"].isin(
                    excluded_variables
                )
            ]
            ["Variável"]
            .tolist()
        )    
    @staticmethod
    def plot_selected_boxplots(
        df: pd.DataFrame,
        variables: list[str],
    ) -> None:
        """
        Gera boxplots para um conjunto específico
        de variáveis.

        Parameters
        ----------
        df : pd.DataFrame
            Dataset de análise.

        variables : list[str]
            Variáveis que serão plotadas.
        """

        for column in variables:

            plt.figure(
                figsize=(8, 1.4)
            )

            sns.boxplot(
                x=df[column],
                color="#4C78A8",
            )

            plt.title(
                f"Distribuição e Possíveis Outliers - {column}"
            )

            plt.xlabel(column)

            plt.tight_layout()

            plt.show()