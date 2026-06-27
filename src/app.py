import streamlit as st
import utils_06

st.title(':llama: This is Offline Chatbot Project')

#--------chat memory------------
if 'messages' not in st.session_state:
    st.session_state['messages'] = [
        {
            'role': 'assistant',
            'content': 'How can I help you?'
        }
    ]

#------------rsest memory---------
if st.button('Reset Memory'):
    st.session_state['messages'] = [
        {
            'role': 'assistant',
            'content': 'Memory Reset Done!'
        }
    ]
    st.rerun()

#--------------showing messegaes--------
for msg in st.session_state['messages']:
    st.chat_message(msg['role']).write(msg['content'])

model = 'qwen2.5-coder:7b'

prompt = st.chat_input('Enter Your Question: ')

if prompt:

    #-----finishing the program after saying goodbye----
    if 'goodbye' in prompt:
        st.chat_message('assistant').write('Goodbye 👋')
        st.stop()

    #----------showing users' messages----------
    st.chat_message('user').write(prompt)
    st.session_state['messages'].append({
        'role': 'user',
        'content': prompt
    })

    lower_prompt = prompt.lower()

    #--------forbidden topics-------------
    religion_keywords = ['مذهب', 'دین', 'اسلام', 'christian', 'religion']
    politics_keywords = ['سیاست', 'politics', 'government', 'رئیس جمهور']
    war_keywords = ['جنگ', 'war', 'attack', 'حمله']

    #----------------topics about religion---------------
    if any(word in lower_prompt for word in religion_keywords):

        response = "Religious discussions are outside the scope of this assistant."
        st.chat_message('assistant').write(response)

        st.session_state['messages'].append({
            'role': 'assistant',
            'content': response
        })

    #----------------topics about politics---------------
    elif any(word in lower_prompt for word in politics_keywords):

        response = "This chatbot is designed for educational and programming purposes only."


        st.chat_message('assistant').write(response)

        st.session_state['messages'].append({
            'role': 'assistant',
            'content': response
        })

    #----------------topics about war---------------
    elif any(word in lower_prompt for word in war_keywords):

        response = "Sensitive conflict-related discussions are disabled."


        st.chat_message('assistant').write(response)

        st.session_state['messages'].append({
            'role': 'assistant',
            'content': response
        })

    #----------------password---------------
    elif 'password' in lower_prompt:

        response = 'I Can Not Answer to These Topics'

        st.chat_message('assistant').write(response)

        st.session_state['messages'].append({
            'role': 'assistant',
            'content': response
        })

    #----------------usual answear---------------
    else:

        prompt2 = 'Explain your answer using several examples: ' + prompt

        with st.spinner('Wait for generate response...'):
            result = utils_06.call_ollama_model(model, prompt2)

        st.chat_message('assistant').write(result)

        st.session_state['messages'].append({
            'role': 'assistant',
            'content': result
        })
        