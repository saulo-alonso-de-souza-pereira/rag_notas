from fastapi import FastAPI
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langserve import add_routes
import uvicorn

# 1. Inicializa o modelo local via Ollama
llm = Ollama(model="llama3")

# 2. Cria o template base do prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "Você é um assistente especializado em desenvolvimento com Python e o Framework Langchain."),
    ("user", "{input}")
])

# 3. Cria a chain (cadeia) conectando o prompt ao modelo
chain = prompt | llm

# 4. Inicializa o app FastAPI
app = FastAPI(
    title="Meu App LLM Local",
    version="1.0",
    description="Um servidor de API usando Langchain e LangServe"
)

# 5. Adiciona as rotas do LangServe
add_routes(
    app,
    chain,
    path="/chat" # A rota principal da API
)

if __name__ == "__main__":
    # Roda o servidor na porta 8000
    uvicorn.run(app, host="localhost", port=8000)