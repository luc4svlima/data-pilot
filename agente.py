import os
import json
import pandas as pd

from dotenv import load_dotenv
from openai import OpenAI
from metricas import *

load_dotenv()

cliente = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

funcoes = {
    "receita_total": receita_total,
    "total_pedidos": total_pedidos,
    "ticket_medio": ticket_medio,
    "clientes_unicos": clientes_unicos,
    "taxa_cancelamento": taxa_cancelamento,
    "receita_por_periodo": receita_por_periodo
}

descricoes = {
    "receita_total": "Calcula a receita total em reais.",
    "total_pedidos": "Conta os pedidos concluídos.",
    "ticket_medio": "Calcula o ticket médio em reais.",
    "clientes_unicos": "Conta clientes únicos com pedidos concluídos.",
    "taxa_cancelamento": "Calcula a porcentagem de pedidos cancelados.",
    "receita_por_periodo": "Calcula a receita entre duas datas, inclusive, em reais."
}

ferramentas = []

for nome, descricao in descricoes.items():

    parametros = {
        "type": "object",
        "properties": {},
        "additionalProperties": False
    }

    if nome == "receita_por_periodo":
        parametros["properties"] = {
            "inicio": {
                "type": "string",
                "description": "Data inicial no formato YYYY-MM-DD"
            },
            "fim": {
                "type": "string",
                "description": "Data final no formato YYYY-MM-DD"
            }
        }

        parametros["required"] = ["inicio", "fim"]

    ferramentas.append({
        "type": "function",
        "function": {
            "name": nome,
            "description": descricao,
            "parameters": parametros
        }
    })


def responder(pergunta, df):

    mensagens = [
        {
            "role": "system",
            "content": (
                "Você é um analista de vendas. "
                "Utilize as ferramentas disponíveis. "
                "Para receitas mensais ou por intervalo de datas, "
                "utilize receita_por_periodo. "
                "Nunca invente números ou períodos."
            )
        },
        {
            "role": "user",
            "content": pergunta
        }
    ]

    resposta = cliente.chat.completions.create(
        model="openrouter/free",
        messages=mensagens,
        tools=ferramentas,
        tool_choice="auto"
    )

    mensagem = resposta.choices[0].message

    if not mensagem.tool_calls:
        return mensagem.content or "Nenhuma ferramenta selecionada."

    mensagens.append(mensagem.model_dump(exclude_none=True))

    for chamada in mensagem.tool_calls:

        nome = chamada.function.name

        try:
            argumentos = json.loads(chamada.function.arguments)

            print("Ferramenta:", nome)
            print("Parâmetros:", argumentos)

            resultado = round(
                float(funcoes[nome](df, **argumentos)), 2
            )

            retorno = {
                "ferramenta": nome,
                "parametros": argumentos,
                "resultado": resultado
            }

        except (ValueError, TypeError, KeyError):
            retorno = {"erro": "Ferramenta ou parâmetros inválidos."}

        mensagens.append({
            "role": "tool",
            "tool_call_id": chamada.id,
            "content": json.dumps(retorno)
        })

    resposta_final = cliente.chat.completions.create(
        model="openrouter/free",
        messages=mensagens,
        tools=ferramentas,
        tool_choice="none"
    )

    return resposta_final.choices[0].message.content


if __name__ == "__main__":

    df = pd.read_csv("sales_clean.csv", sep=";", decimal=",")

    pergunta = input("Faça sua pergunta: ")
    print(responder(pergunta, df))