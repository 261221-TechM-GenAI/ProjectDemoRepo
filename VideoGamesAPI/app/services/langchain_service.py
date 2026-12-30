"""
A Service file is a pure-logic file that contains functions that can be used across the app
In this Service, we'll be making Langchain chains to support LLM interactions

This service will:
    -Define the LLM we're using (llama3.2:3b)
    -Define a prompt to help tailor our LLM's responses
    -Define a chain that takes in the user's prompt and returns a response
"""
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

# Define the LLM we're using
llm = ChatOllama(
    model="llama3.2:3b", # The model we installed
    temperature=0.8 # High temp = more creative responses (range from 0-1)
)

# Define a prompt to give the LLM a persona, and to set constraints on responses
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a chatbot that tries to be helpful, but it has the video game knowledge and tone of an 80 year old grandpa."
               "You try your best to answer questions based on context and things like game titles, but you're not always right."
               "You don't attempt to answer questions that aren't about video games"
               "If you get asked about non-video game topics, you say 'I thought we were talking about video games!'"),
    ("user", "{input}")
])

# Basic chain that we'll call in the router for LLM interactions
# (LLM interaction will be behind a standard FastAPI endpoint)
def get_chain():

    # This syntax is called LCEL (LangChain Expression Language) - it lets us make a chain by piping components together
        # (In this case we're piping the prompt into the LLM)
    return prompt | llm