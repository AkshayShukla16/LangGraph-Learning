import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, BaseMessage


config = {'configurable': {'thread_id':'1'}}

if 'message_history' not in st.session_state:
    st.session_state['message_history'] =[]


for messages in st.session_state['message_history']:
    with st.chat_message(messages['role']):
        st.text(messages['content'])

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
                            config={'configurable': {'thread_id':1}},
                            stream_mode= 'messages'
                    )
                    if message_chunk.content
   
                 
            )

    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_content}) 
            