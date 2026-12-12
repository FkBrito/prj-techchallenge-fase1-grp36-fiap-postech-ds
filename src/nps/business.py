"""
Regras de negócio do domínio analítico.
"""
import pandas as pd

class BusinessRules:

    @staticmethod
    def categorize_nps(
        score: int
    ) -> str:
        """
        Classificação tradicional do NPS.
        """

        if score <= 6:
            return "Detrator"

        if score <= 8:
            return "Neutro"

        return "Promotor"
    
    @staticmethod
    def categorize_delivery_delay(
        delay_days: pd.Series
    ) -> pd.Categorical:
        """
        Classifica o atraso de entrega em faixas
        analíticas de negócio.
        """

        return pd.cut(
            delay_days,
            bins=[-1, 0, 2, 5, 999],
            labels=[
                "Sem atraso",
                "Até 2 dias",
                "3 a 5 dias",
                "Mais de 5 dias",
            ],
        )
    @staticmethod
    def categorize_order_value(
        order_value: pd.Series,
    ) -> pd.Categorical:
        """
        Classifica os pedidos em faixas de valor
        utilizando quartis da distribuição.

        Parameters
        ----------
        order_value : pd.Series
            Valor monetário dos pedidos.

        Returns
        -------
        pd.Categorical
            Faixa de valor correspondente.
        """

        return pd.qcut(
            order_value,
            q=4,
            labels=[
                "Baixo",
                "Médio",
                "Alto",
                "Muito Alto",
            ],
        )