# Data Pilot — Análise Inteligente de Vendas

Projeto desenvolvido durante o bootcamp da DIO, com o objetivo de integrar análise de dados, visualização interativa e agentes de inteligência artificial.

## Objetivo

Desenvolver uma aplicação capaz de transformar dados de vendas em indicadores de desempenho e permitir consultas em linguagem natural, utilizando um LLM integrado a funções Python.

## Funcionalidades

- Tratamento e padronização dos dados.
- Dashboard interativo com indicadores comerciais.
- Visualização da receita mensal e por categoria.
- Exploração e exportação de dados filtrados.
- Chat integrado a um modelo de linguagem.
- Execução de funções Python por meio de Function Calling.
- Consultas de receita por períodos personalizados.

## Tecnologias

- Python
- Pandas
- Streamlit
- Streamlit Extras
- Plotly
- OpenRouter
- OpenAI SDK
- Python-dotenv

## Arquitetura

A aplicação foi desenvolvida de maneira modular:

| Arquivo | Responsabilidade |
|---|---|
| preprocessamento.py | Tratamento e padronização dos dados |
| metricas.py | Funções de cálculo e regras de negócio |
| agente.py | Integração com o LLM e chamada de ferramentas |
| app.py | Dashboard e visualização dos indicadores |
| pages/Chat.py | Interface conversacional |
| .streamlit/config.toml | Identidade visual |

O modelo de linguagem interpreta as perguntas e seleciona as ferramentas disponíveis. Os cálculos são realizados pelo Python, e seus resultados são encaminhados ao LLM para elaboração da resposta.

## Base de dados

O projeto utiliza uma base sintética disponibilizada pela comunidade da DIO, contendo 500 registros de pedidos.

Fonte: [sales.csv](https://github.com/namaca/data-pilot/blob/main/data/sales.csv)

O tratamento preserva o arquivo original e gera uma versão padronizada, denominada `sales_clean.csv`.

## Ferramentas do agente

- `receita_total()`
- `total_pedidos()`
- `ticket_medio()`
- `clientes_unicos()`
- `taxa_cancelamento()`
- `receita_por_periodo()`

## Melhorias implementadas

Foi desenvolvida uma ferramenta parametrizada para calcular a receita entre duas datas.

O LLM interpreta o período solicitado pelo usuário e fornece os parâmetros necessários à função Python.

Também foram realizadas melhorias na interface, incluindo identidade visual personalizada, exploração interativa dos registros e exportação de dados filtrados.

## Resultados

| Indicador | Resultado |
|---|---:|
| Receita total | R$ 653.416,96 |
| Pedidos concluídos | 295 |
| Ticket médio | R$ 2.214,97 |
| Clientes únicos | 94 |
| Taxa de cancelamento | 41% |
| Receita de novembro de 2025 | R$ 39.114,24 |

## Instalação e execução

Recomenda-se utilizar Python 3.12 em um ambiente virtual.

Instale as dependências:

```bash
pip install -r requirements.txt
```

Crie um arquivo `.env` seguindo o modelo `.env.example` e configure sua chave de API do OpenRouter.

```text
OPENROUTER_API_KEY=sua_chave
```

Execute o pré-processamento:

```bash
python preprocessamento.py
```

Inicie a aplicação:

```bash
streamlit run app.py
```

## Demonstração

### Dashboard

![Dashboard](docs/painel.png)

### Assistente de IA

![Chat](docs/chat.png)

## Limitações

- O agente está restrito às ferramentas implementadas.
- As consultas são realizadas sobre a base completa, independentemente dos filtros do dashboard.
- O histórico do chat é visual, sem memória conversacional no LLM.
- A ausência de registros em um período pode resultar em receita zero.
- Os modelos gratuitos possuem limites de utilização e podem apresentar comportamentos diferentes.
- Os testes funcionais não garantem a ausência de alucinações ou erros de interpretação.

## Autor

Lucas Vieira Lima dos Santos

Graduando em Engenharia Química — UERJ.