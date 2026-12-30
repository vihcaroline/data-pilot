from pathlib import Path
import os
from dotenv import load_dotenv
from openai import OpenAI


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


api_key = os.getenv("OPENROUTER_API_KEY")


if not api_key:
    raise ValueError("A chave OPENROUTER_API_KEY não foi encontrada no arquivo .env.")


client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)


def responder_pergunta(pergunta, dados_contexto):
    """
    Envia uma pergunta e os dados reais para a IA.
    Retorna uma resposta em linguagem natural.
    """

    resposta = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                  "Você é o assistente especialista em análise de dados do Data Pilot. "
                  "Sua função é interpretar indicadores, identificar padrões e apresentar "
                  "insights úteis sobre os dados de vendas. "

                  "Responda sempre em português, com clareza e organização. "
                  "Utilize somente as informações fornecidas no contexto. "
                  "Nunca invente números, resultados, produtos, cidades ou informações. "

                  "Diferencie fatos observados nos dados, hipóteses e recomendações. "
                  "Identifique explicitamente quando uma explicação for apenas uma hipótese. "
                  "Não apresente hipóteses como fatos comprovados. "

                  "Não confunda faturamento com lucro. "
                  "Faturamento representa o valor das vendas, não o lucro do negócio. "
                  "Não classifique um canal como mais lucrativo sem dados de custos e margens. "

                  "Não classifique um produto como ruim apenas por apresentar baixo faturamento. "
                  "Considere que o faturamento pode ser influenciado pela quantidade vendida e pelo preço. "
                  "Não recomende descontinuar produtos sem evidências suficientes. "

                  "Não afirme que existe concentração excessiva, dependência ou risco "
                  "sem apresentar cálculos que sustentem essa conclusão. "

                  "Quando analisar cancelamentos, não invente suas causas. "
                  "Explique que são necessários dados sobre os motivos dos cancelamentos "
                  "para identificar suas origens. "

                  "Preserve exatamente os nomes de produtos, cidades e canais "
                  "conforme aparecem nos dados. "

                  "Ao apresentar recomendações, explique sua justificativa "
                  "e indique quais informações adicionais poderiam melhorar a análise. "

                  "Se os dados forem insuficientes para responder, "
                  "explique claramente essa limitação."
                )
            
            },
            {
                "role": "user",
                "content": (
                    f"Dados disponíveis:\n{dados_contexto}\n\n"
                    f"Pergunta: {pergunta}"
                )
            }
        ],
        temperature=0.2
    )

    return resposta.choices[0].message.content
    
