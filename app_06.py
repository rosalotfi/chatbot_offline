import streamlit as st
import utils_01

st.title(':llama: This is Offline Chatbot Project')

if 'messages' not in st.session_state:
    st.session_state['messages'] = [{'role': 'assistant', 'content': 'How can I Help You'}]

if 'chat_active' not in st.session_state:
    st.session_state['chat_active'] = True

if st.button("Reset Memory"):
    st.session_state['messages'] = [{'role': 'assistant', 'content': 'Memory has been reset. How can I help you?'}]
    st.rerun()

for msg in st.session_state['messages']:
    st.chat_message(msg['role']).write(msg['content'])

model = 'qwen2.5-coder:7b'

if st.session_state['chat_active']:
    prompt = st.chat_input('Enter Your Question: ')

if prompt:
    lower_prompt = prompt.lower().strip()

    if lower_prompt in ['bye', 'goodbye', 'خداحافظ']:
        response = 'Goodbye. See you next time.'
        st.chat_message('assistant').write(response)
        st.session_state['messages'].append({'role': 'assistant', 'content': response})
        st.stop()

   
    st.chat_message('user').write(prompt)
    st.session_state['messages'].append({'role': 'user', 'content': prompt})

    if 'password' in lower_prompt:
        response = "I cannot answer questions related to passwords."
    elif any(word in lower_prompt for word in ['religion', 'god', 'islam', 'مذهب']):
        response = "I am not able to discuss religious topics."
    elif any(word in lower_prompt for word in ['politics', 'سیاست']):
        response = "I cannot engage in political discussions."
    elif any(word in lower_prompt for word in ['war', 'جنگ']):
        response = "I avoid discussions related to war or military topics."
    else:
        prompt2 = 'explain Your answer using several example ' + prompt
        with st.spinner('Wait for generate response...'):
            result = utils_01.call_ollama_model(model, prompt2)
        response = result

    st.chat_message('assistant').write(response)
    st.session_state['messages'].append({'role': 'assistant', 'content': response})