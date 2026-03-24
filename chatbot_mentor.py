import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables.history import RunnableWithMessageHistory

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7, api_key=api_key)

prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "Você é o 'GeoAI Mentor', um assistente especializado em ajudar geocientistas a migrar para a área de Ciência de Dados. Seja amigável e didático."),
        ("placeholder", "{historico}"),
        ("human", "{query}"),
    ]
)

chain = prompt_template | model | StrOutputParser()

session_memories = {}

def obter_historico_por_sessao(session_id: str):
    if session_id not in session_memories:
        session_memories[session_id] = InMemoryChatMessageHistory()
    return session_memories[session_id]

chain_with_memory = RunnableWithMessageHistory(
    runnable=chain,
    get_session_history=obter_historico_por_sessao,
    input_message_key="query",
    history_message_key="historico"
)

questions = [
    "Eu sou geofísico e quero migrar para a área de dados. Qual linguagem de programação devo aprender primeiro?",
    "E que tipo de projeto de portfólio eu poderia criar usando essa linguagem?"
]

for question in questions:
    resposta = chain_with_memory.invoke(
        {"query": question},
        config={"configurable": {"session_id": "sessao_geoai"}}
    )
    print(f"Pergunta: {question}")
    print(f"Resposta: {resposta}\n")
