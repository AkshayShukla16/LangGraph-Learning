from langgraph.graph import StateGraph, START, END
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, BaseMessage
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from typing import TypedDict, Annotated
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages  # work similar to operator.add() but more optimized also work cleanly for the basemessage
import sqlite3

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash")

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


def chat_node(state: ChatState):

    all_messages  = state['messages']

    response = llm.invoke(all_messages)

    return {'messages' : [response]}


graph = StateGraph(ChatState)

graph.add_node('chat_node', chat_node)

graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)

connectiong_string = sqlite3.connect(database='chatbot.db', check_same_thread= False)

checkpointer = SqliteSaver(conn=connectiong_string)

chatbot = graph.compile(checkpointer= checkpointer)




def retrieve_all_thread_vals():

    all_threads_vals = set()
    for items in checkpointer.list(None):
        all_threads_vals.add(items.config['configurable']['thread_id'])

    return (list(all_threads_vals))
'''
StreamData = chatbot.stream(
    {'messages': [HumanMessage(content='How to make the maggie at home?')]}, 
    config={'configurable': {'thread_id':1}},
    stream_mode= 'messages'   # stream modes are update ets, here messages are used for one by one

)
print(type(StreamData))
print(StreamData)


for message_chunk, metadata in StreamData:
    if message_chunk.content:
        print(message_chunk.content[0]['text'], end=" ", flush=True)



'''


