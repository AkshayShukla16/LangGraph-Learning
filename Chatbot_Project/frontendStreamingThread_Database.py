import streamlit as st
from LangGraph_Backend_DataBase import chatbot, retrieve_all_thread_vals
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, BaseMessage
import uuid

# -------------------- Dynamic Thread ID ----------------------------------

def GenerateThreadID():
     thread_id = uuid.uuid4()
     return thread_id

def reset_chat():
     Newthreadid = GenerateThreadID()
     st.session_state['thread_id'] =Newthreadid
     StorethreadId(Newthreadid)
     st.session_state['message_history'] =[]

def StorethreadId(thread_id):
     if thread_id not in st.session_state['chat_thread']:
          st.session_state['chat_thread'].append(thread_id)
     

def load_converstaion(thread_id):
     state = chatbot.get_state(config={'configurable':{'thread_id':thread_id}})

     if state.values:
          return state.values['messages']
     else:
          return []

     #return chatbot.get_state(config={'configurable':{'thread_id':thread_id}}).values['messages']
     #return mystate.values['messages'][0].content
     #return chatbot.get_state(config={'configurable':{'thread_id': thread_id}}).values['messages'][0]['text']



if 'message_history' not in st.session_state:
    st.session_state['message_history'] =[]

if 'thread_id' not in st.session_state:
     st.session_state['thread_id'] = GenerateThreadID()

if 'chat_thread' not in st.session_state:
    st.session_state['chat_thread'] = retrieve_all_thread_vals()

StorethreadId(st.session_state['thread_id'])

## --------------------- UI SIDEBAR PART ----------------------------------

st.sidebar.title("ChatBot Using LangGraph")
if st.sidebar.button("New Chat"):
     reset_chat()

st.sidebar.header("Conversation List")

for allthread in st.session_state['chat_thread']:
     if st.sidebar.button(str(allthread)):
          st.session_state['thread_id'] = allthread
          messages = load_converstaion(allthread)
          

          temp_message = []

          for msg in messages:
               if isinstance(msg, HumanMessage):
                    role= 'user'
               else:
                    role ='assistant'
               # Extract string content safely whether content is str or a list of blocks
               if isinstance(msg.content, list):
                    text_content = msg.content[0].get('text', '') if isinstance(msg.content[0], dict) else str(msg.content[0])
               else:
                    text_content = msg.content
               temp_message.append({'role':role, 'content':text_content})
          st.session_state['message_history']= temp_message



# -------------------------------------------------------------------------
for messages in st.session_state['message_history']:
    with st.chat_message(messages['role']):
        st.text(messages['content'])

config = {'configurable': {'thread_id': st.session_state['thread_id']}}
user_input = st.chat_input('Type here')

if user_input:

    st.session_state['message_history'].append({'role': 'user', 'content': user_input}) 
    with st.chat_message('user'):
        st.text(user_input)

    # response = chatbot.stream({'messages': [HumanMessage(content=user_input)]}, config=config, stream_mode='messages')
    # ai_content = response['messages'][-1].content[0]['text']

    # st.session_state['message_history'].append({'role': 'assistant', 'content': ai_content}) 

    with st.chat_message('assistant'):
            ai_content = st.write_stream(
                 
                    message_chunk.content[0]['text'] for message_chunk, metadata in chatbot.stream(
                            {'messages': [HumanMessage(content=user_input)]}, 
                            config= config,
                            stream_mode= 'messages'
                    )
                    if message_chunk.content
   
                 
            )

    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_content}) 
            