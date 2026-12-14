"""
Módulo de acesso aos dados (Data Access Layer - DAL).

Responsável por centralizar a localização, leitura e
persistência dos artefatos de dados utilizados no
projeto NPS.

Responsabilidades
-----------------
- Carregar datasets RAW.
- Carregar datasets processados.
- Carregar dicionário de dados.
- Persistir atualizações do dicionário de dados.
"""

from pathlib import Path
import pandas as pd

class NPSDataset:
    """
    Serviço de acesso aos datasets do projeto.

    Esta classe abstrai a localização física dos
    arquivos utilizados durante o ciclo analítico.
    """

    RAW_DATASET_PATH = (
        "data/raw/desafio_nps_fase_1.csv"
    )

    PROCESSED_DATASET_PATH = (
        "data/processed/nps_clean.csv"
    )

    DATA_DICTIONARY_PATH = (
        "data/external/data_dictionary.csv"
    )

    def __init__(self) -> None:
        """
        Inicializa a camada de acesso aos dados.
        """

        self.project_root = (
            Path(__file__)
            .resolve()
            .parents[2]
        )

    def locate_file(
        self,
        relative_path: str,
    ) -> Path:
        """
        Localiza um arquivo dentro da estrutura
        do projeto.

        Parameters
        ----------
        relative_path : str
            Caminho relativo do arquivo.

        Returns
        -------
        Path
            Caminho absoluto do arquivo localizado.

        Raises
        ------
        FileNotFoundError
            Caso o arquivo não exista.
        """

        file_path = (
            self.project_root / relative_path
        )

        if not file_path.exists():
            raise FileNotFoundError(
                f"Arquivo não encontrado: {file_path}"
            )

        return file_path

    def load_raw(self) -> pd.DataFrame:
        """
        Carrega o dataset bruto utilizado
        no projeto.

        Returns
        -------
        pd.DataFrame
            Dataset RAW.
        """

        return pd.read_csv(
            self.locate_file(
                self.RAW_DATASET_PATH
            )
        )

    def load_processed(self) -> pd.DataFrame:
        """
        Carrega o dataset processado utilizado
        durante a análise exploratória.

        Returns
        -------
        pd.DataFrame
            Dataset tratado.
        """

        return pd.read_csv(
            self.locate_file(
                self.PROCESSED_DATASET_PATH
            )
        )

    def load_data_dictionary(
        self,
    ) -> pd.DataFrame:
        """
        Carrega o dicionário oficial de dados.

        Returns
        -------
        pd.DataFrame
            Metadados e descrições das variáveis.
        """

        return pd.read_csv(
            self.locate_file(
                self.DATA_DICTIONARY_PATH
            ),
            sep=",",
            encoding="utf-8",
        )

    def save_data_dictionary(
        self,
        data_dictionary: pd.DataFrame,
    ) -> None:
        """
        Persiste o dicionário de dados atualizado.

        Parameters
        ----------
        data_dictionary : pd.DataFrame
            DataFrame contendo o dicionário de dados
            enriquecido ou atualizado.
        """

        data_dictionary.to_csv(
            self.locate_file(
                self.DATA_DICTIONARY_PATH
            ),
            sep=",",
            encoding="utf-8",
            index=False,
        )
        
    def save_data_processed(
            self,
            data_changed: pd.DataFrame,
        ) -> None:
            """
            Persiste o dataset processado.

            Parameters
            ----------
            data_changed : pd.DataFrame
                DataFrame contendo o dataset processado
                enriquecido ou atualizado.
            """
    
            data_changed.to_csv(
                self.locate_file(
                    self.PROCESSED_DATASET_PATH
                ),
                sep=",",
                encoding="utf-8",
                index=False,
            )
            
    def get_dictionary_variable_description(
        self,
        data_dictionary: pd.DataFrame,
        variable: str
    ):
        
        """
            Carrega o dicionário oficial de dados.
        
            Returns
            -------
            data_dictionary["variavel"] str
                Descrições da variável.
        """
        return (
            data_dictionary
            .loc[
                data_dictionary["variavel"] == variable,
                "descricao"
            ]
            .iloc[0]
        )