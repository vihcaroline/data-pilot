# 📊 Data Pilot

## 🇧🇷 Português

### Sobre o projeto

O Data Pilot é uma aplicação interativa de análise de dados de vendas desenvolvida em Python, que combina um dashboard com um assistente de inteligência artificial para facilitar a interpretação de indicadores comerciais.

O projeto permite visualizar resultados, identificar padrões e consultar informações sobre vendas por meio de perguntas em linguagem natural.

### Funcionalidades

- Processamento e limpeza de dados;
- Cálculo de indicadores de desempenho (KPIs);
- Visualização interativa dos dados;
- Faturamento por mês, categoria, produto, cidade e canal;
- Análise de pedidos concluídos e cancelados;
- Identificação de pontos de atenção;
- Assistente de inteligência artificial integrado;
- Interpretação dos dados em linguagem natural;
- Diferenciação entre fatos, hipóteses e recomendações.

### Tecnologias utilizadas

- Python;
- Pandas;
- Streamlit;
- Plotly;
- OpenAI SDK;
- OpenRouter API;
- Python-dotenv;
- Git e GitHub.

### Estrutura do projeto

```text
Data Pilot/
├── data/
│   └── sales.csv
├── data_processed/
│   └── sales_clean.csv
├── ai_chat.py
├── app.py
├── main.py
├── metrics.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### Indicadores disponíveis

| Indicador | Descrição |
|---|---|
| Faturamento | Valor das vendas concluídas |
| Total de pedidos | Quantidade de pedidos concluídos |
| Ticket médio | Faturamento dividido pelo total de pedidos concluídos |
| Total de clientes | Quantidade de clientes distintos |
| Taxa de cancelamento | Percentual de pedidos cancelados |

### Como executar o projeto

**1. Clone o repositório**

```bash
git clone https://github.com/vihcaroline/data-pilot.git
```

**2. Acesse a pasta**

```bash
cd data-pilot
```

**3. Crie um ambiente virtual**

```bash
python -m venv .venv
```

**4. Ative o ambiente virtual**

```bash
source .venv/bin/activate
```

**5. Instale as dependências**

```bash
pip install -r requirements.txt
```

**6. Configure a chave da API**

```bash
cp .env.example .env
```

Abra o arquivo `.env` e substitua o valor de exemplo pela sua própria chave:

```env
OPENROUTER_API_KEY=sua_chave_aqui
```

**7. Execute o dashboard**

```bash
python -m streamlit run app.py
```

### Exemplos de perguntas ao assistente

- Qual foi o faturamento total?
- Qual categoria apresentou maior faturamento?
- Qual foi o mês com melhor desempenho em faturamento?
- Quais são os principais pontos de atenção?
- Quais recomendações podem ser sugeridas a partir dos dados?
- É possível calcular o lucro total com os dados disponíveis?

### Limitações

- O faturamento não representa necessariamente o lucro.
- A ausência de custos e despesas impede o cálculo do lucro.
- Os motivos dos cancelamentos não podem ser determinados sem informações adicionais.
- As respostas da inteligência artificial podem conter erros e devem ser verificadas com os dados originais.
- A utilização da API pode gerar custos, dependendo do modelo e da configuração da conta.

### Objetivo educacional

Este projeto foi desenvolvido para fins de aprendizagem e desenvolvimento de habilidades em análise de dados, programação Python, visualização de dados e integração com inteligência artificial.

---

## 🇺🇸 English

### About the project

Data Pilot is an interactive sales data analysis application developed in Python. It combines a dashboard with an artificial intelligence assistant to facilitate the interpretation of business indicators.

The application allows users to visualize results, identify patterns, and ask questions about sales data using natural language.

### Features

- Data cleaning and processing;
- Key performance indicator (KPI) calculation;
- Interactive data visualization;
- Revenue analysis by month, category, product, city, and channel;
- Completed and canceled order analysis;
- Identification of areas requiring attention;
- Integrated artificial intelligence assistant;
- Natural language data interpretation;
- Distinction between facts, hypotheses, and recommendations.

### Technologies

- Python;
- Pandas;
- Streamlit;
- Plotly;
- OpenAI SDK;
- OpenRouter API;
- Python-dotenv;
- Git and GitHub.

### Key performance indicators

| Indicator | Description |
|---|---|
| Revenue | Total value of completed sales |
| Total orders | Number of completed orders |
| Average order value | Revenue divided by completed orders |
| Total customers | Number of distinct customers |
| Cancellation rate | Percentage of canceled orders |

### How to run the project

**1. Clone the repository**

```bash
git clone https://github.com/vihcaroline/data-pilot.git
```

**2. Access the project folder**

```bash
cd data-pilot
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment (Linux)**

```bash
source .venv/bin/activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Configure the API key**

```bash
cp .env.example .env
```

Open the `.env` file and replace the example value with your own API key.

**7. Run the dashboard**

```bash
python -m streamlit run app.py
```

### Example questions for the assistant

- What was the total revenue?
- Which category generated the highest revenue?
- Which month had the highest revenue?
- What are the main areas requiring attention?
- What recommendations can be made based on the data?
- Is it possible to calculate total profit with the available data?

### Limitations

- Revenue does not necessarily represent profit.
- The absence of costs and expenses prevents profit calculation.
- Cancellation reasons cannot be determined without additional information.
- AI-generated responses may contain errors and should be verified against the original data.
- API usage may incur costs depending on the model and account configuration.

### Educational purpose

This project was developed for educational purposes to improve skills in data analysis, Python programming, data visualization, and artificial intelligence integration.

---

**Developed as part of a DIO educational challenge.**
