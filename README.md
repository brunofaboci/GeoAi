# GeoAI Mentor

Este projeto contém um script Python simples que usa LangChain + OpenAI para simular um assistente chamado `GeoAI Mentor`. O objetivo do assistente é responder perguntas de geocientistas que querem migrar para a área de Ciência de Dados.

## Arquivo principal

O script principal é [`chatbot_mentor.py`](/home/brunofaboci/Documentos/projetos/geoAi/chatbot_mentor.py).

## Como o script funciona

O fluxo do script é o seguinte:

1. Carrega variáveis de ambiente com `load_dotenv()`.
2. Lê a chave `OPENAI_API_KEY` do arquivo `.env`.
3. Inicializa um modelo de chat da OpenAI com `ChatOpenAI`.
4. Define um prompt de sistema com a persona do assistente.
5. Cria uma cadeia (`chain`) que:
   - recebe a pergunta do usuário,
   - envia o contexto para o modelo,
   - converte a resposta em texto puro.
6. Mantém um histórico de conversa em memória por sessão.
7. Executa duas perguntas de exemplo e imprime as respostas no terminal.

## Memória da conversa

O script usa `RunnableWithMessageHistory` com `InMemoryChatMessageHistory`. Isso significa que:

- o histórico das mensagens é preservado durante a execução do programa;
- as perguntas seguintes usam o contexto das perguntas anteriores;
- a memória é temporária e é perdida quando o script termina.

## Perguntas executadas

Atualmente, o script envia automaticamente estas duas perguntas:

- "Eu sou geofísico e quero migrar para a área de dados. Qual linguagem de programação devo aprender primeiro?"
- "E que tipo de projeto de portfólio eu poderia criar usando essa linguagem?"

Essas perguntas estão definidas na lista `questions` dentro de [`chatbot_mentor.py`](/home/brunofaboci/Documentos/projetos/geoAi/chatbot_mentor.py).

## Pré-requisitos

- Python 3.12 ou compatível
- ambiente virtual ativo
- dependências instaladas com `requirements.txt`
- chave válida da OpenAI no arquivo `.env`

Exemplo de `.env`:

```env
OPENAI_API_KEY=sua_chave_aqui
```

## Instalação

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Execução

Com o ambiente virtual ativo, rode:

```bash
python3 chatbot_mentor.py
```

O resultado será exibido no terminal, mostrando cada pergunta e a respectiva resposta gerada pelo modelo.

## Estrutura atual do script

- `load_dotenv()`: carrega variáveis do `.env`
- `ChatOpenAI`: conecta o script ao modelo da OpenAI
- `ChatPromptTemplate`: monta a conversa com mensagem de sistema, histórico e pergunta atual
- `StrOutputParser`: transforma a saída do modelo em texto
- `RunnableWithMessageHistory`: injeta memória na execução da chain

## Limitações atuais

- o script não recebe entrada interativa do usuário;
- as perguntas estão fixas no código;
- a memória existe apenas enquanto o processo estiver rodando;
- o modelo configurado no script pode precisar ser atualizado dependendo da disponibilidade da sua conta OpenAI.

## Possíveis melhorias

- transformar o script em chatbot interativo no terminal;
- salvar histórico em arquivo ou banco de dados;
- permitir troca de modelo por variável de ambiente;
- adicionar tratamento de erros para chave ausente ou inválida.
