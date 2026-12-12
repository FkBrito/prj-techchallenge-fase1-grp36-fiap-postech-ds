# prj-techchallenge-fase1-grp36-fiap-postech-ds

<a target="_blank" href="https://cookiecutter-data-science.drivendata.org/">
    <img src="https://img.shields.io/badge/CCDS-Project%20template-328F97?logo=cookiecutter" />
</a>

## Tech Challenge Fase 1 | FIAP Pós-Tech Data Science

### Análise dos fatores que influenciam o Net Promoter Score (NPS) em um e-commerce

**Grupo 36**

---

## Documento de Referência

O documento oficial do desafio está disponível em:

- [IAST - Fase 1 - Tech Challenge.pdf](docs/IAST%20-%20Fase%201%20-%20Tech%20Challenge.pdf)

---
## Documentação Complementar

O histórico das decisões, hipóteses e evolução do projeto está registrado em:

- [worklog.docx](docs/worklog.docx)

---

## Dicionário de Dados

O dicionário utilizado na análise está disponível em:

- [data_dictionary.csv](data/external/data_dictionary.csv)

---

## Objetivo do Projeto

Analisar os fatores operacionais que influenciam a satisfação dos clientes de um e-commerce, representada pelo Net Promoter Score (NPS), gerando insights para apoiar decisões de negócio e futuras abordagens preditivas.

---

## Problema de Negócio

Com o crescimento acelerado do e-commerce, a empresa passou a lidar com um volume cada vez maior de pedidos, entregas e interações com clientes. Embora esse crescimento tenha gerado ganhos de escala, também aumentou a complexidade operacional e a variabilidade da satisfação dos consumidores.

O desafio consiste em compreender quais fatores relacionados a pedidos, logística e atendimento possuem maior influência sobre o NPS, permitindo que a organização atue de forma preventiva antes da aplicação das pesquisas de satisfação.

---

## Base de Dados

A base utilizada foi disponibilizada como parte do Tech Challenge Fase 1 da FIAP Pós-Tech.

O dataset possui:

- 2.500 registros;
- 19 variáveis;
- Informações relacionadas a:
  - Perfil dos clientes;
  - Pedidos;
  - Logística;
  - Atendimento;
  - Indicadores de satisfação.

### Variável Alvo

A variável alvo deste estudo é:

```text
nps_score
```

Esta variável representa a avaliação de satisfação atribuída pelo cliente ao final da jornada de compra.

---

## Metodologia Utilizada

A organização do projeto segue as etapas da metodologia CRISP-DM:

1. Business Understanding
2. Data Understanding
3. Data Preparation
4. Exploratory Data Analysis (EDA)
5. Business Insights
6. Predictive Approach (Opcional)
7. Executive Storytelling

Internamente, os notebooks utilizam uma estrutura baseada em:

```text
Contexto
↓
Descoberta
↓
Conclusão
```

abordagem inspirada nos conceitos de Storytelling com Dados estudados ao longo da disciplina.

---

## Estrutura dos Notebooks

| Notebook | Objetivo |
|-----------|-----------|
| 01_business_understanding.ipynb | Entendimento do problema de negócio, definição da variável alvo e hipóteses iniciais |
| 02_data_diagnosis.ipynb | Diagnóstico da estrutura e qualidade dos dados |
| 03_data_cleaning.ipynb | Tratamento e preparação dos dados |
| 04_eda.ipynb | Análise exploratória orientada por perguntas de negócio |
| 05_business_insights.ipynb | Consolidação dos insights e recomendações |
| 06_predictive_approach.ipynb | Reflexão sobre abordagem preditiva (opcional) |
| 07_executive_storytelling.ipynb | Construção da narrativa executiva para apresentação |

---

## Status Atual do Projeto

### Concluído

- Estrutura inicial do projeto
- Configuração do ambiente
- README inicial
- Notebook 01 - Business Understanding
- Notebook 02 - Data Diagnosis

### Em andamento

- Notebook 03 - Data Cleaning

### Planejado

- EDA
- Business Insights
- Predictive Approach
- Executive Storytelling

---

## Instalação e configuração do ambiente

Não é necessário criar uma máquina virtual (VM). Para este projeto, use um ambiente virtual Python (`venv`): ele isola as dependências do projeto sem criar outro sistema operacional. O projeto requer Python 3.12, conforme definido em `pyproject.toml`.

No PowerShell, abra a pasta do projeto — a mesma que contém `pyproject.toml` e `requirements.txt` — e confirme o diretório antes de instalar:

```powershell
Test-Path .\pyproject.toml
```

Prossiga somente se o comando retornar `True`.

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Se o PowerShell bloquear a ativação do ambiente:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\.venv\Scripts\Activate.ps1
```

O prefixo `(.venv)` indica que o ambiente está ativo.

### Seleção do interpretador no VS Code

1. `Ctrl + Shift + P`
2. `Python: Select Interpreter`
3. Selecionar `.venv`
4. No notebook selecionar o mesmo Kernel
5. Reiniciar o Kernel

Para validar:

```powershell
python -c "import sys; print(sys.executable)"
```

---

## Como Reproduzir a Análise

Após configurar o ambiente:

```powershell
.\.venv\Scripts\Activate.ps1
```

Abra o projeto no VS Code.

Os notebooks devem ser executados seguindo a ordem:

```text
01_business_understanding.ipynb

02_data_diagnosis.ipynb

03_data_cleaning.ipynb

04_eda.ipynb

05_business_insights.ipynb

06_predictive_approach.ipynb

07_executive_storytelling.ipynb
```

---

## Registro de Trabalho

Decisões arquiteturais, aprendizados, hipóteses e registros de evolução do projeto encontram-se no diretório:

```text
docs/
```

---

## Organização do Projeto

```
├── LICENSE            <- Open-source license if one is chosen
├── Makefile           <- Makefile with convenience commands like `make data` or `make train`
├── README.md          <- The top-level README for developers using this project.
├── data
│   ├── external       <- Data from third party sources.
│   ├── interim        <- Intermediate data that has been transformed.
│   ├── processed      <- The final, canonical data sets for modeling.
│   └── raw            <- The original, immutable data dump.
│
├── docs               <- A default mkdocs project; see www.mkdocs.org for details
│
├── models             <- Trained and serialized models, model predictions, or model summaries
│
├── notebooks          <- Jupyter notebooks. Naming convention is a number (for ordering),
│                         the creator's initials, and a short `-` delimited description, e.g.
│                         `1.0-jqp-initial-data-exploration`.
│
├── pyproject.toml     <- Project configuration file with package metadata for 
│                         src and configuration for tools like black
│
├── references         <- Data dictionaries, manuals, and all other explanatory materials.
│
├── reports            <- Generated analysis as HTML, PDF, LaTeX, etc.
│   └── figures        <- Generated graphics and figures to be used in reporting
│
├── requirements.txt   <- The requirements file for reproducing the analysis environment, e.g.
│                         generated with `pip freeze > requirements.txt`
│
├── setup.cfg          <- Configuration file for flake8
│
└── src   <- Source code for use in this project.
    │
    ├── __init__.py             <- Makes src a Python module
    │
    ├── config.py               <- Store useful variables and configuration
    │
    ├── dataset.py              <- Scripts to download or generate data
    │
    ├── features.py             <- Code to create features for modeling
    │
    ├── modeling                
    │   ├── __init__.py 
    │   ├── predict.py          <- Code to run model inference with trained models          
    │   └── train.py            <- Code to train models
    │
    └── plots.py                <- Code to create visualizations
```

--------
