import streamlit as st

from router import ASSISTANTS, answer, route

st.set_page_config(page_title="Mini Question Router")
st.title("Mini Question Router")
st.caption("Ask a question. A local model picks the coding, maths or study "
           "assistant, and that assistant answers.")

# Streamlit reruns this whole file after every action, so the chat is kept
# in session_state, which survives between reruns.
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    choice = st.radio("Who should answer?", ["auto", *ASSISTANTS],
                      help="auto lets the model pick. The others skip the "
                           "router and send the question straight there.")
    if st.button("Clear chat"):
        st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if "assistant" in message:
            st.caption(f"Answered by: {message['assistant']}")
        st.markdown(message["content"])

question = st.chat_input("Ask a question")
if question:
    with st.chat_message("user"):
        st.markdown(question)

    try:
        name = route(question) if choice == "auto" else choice
        if name == "unsure":
            st.warning("The router could not pick an assistant for that "
                       "question. Choose one in the sidebar and ask again.")
        else:
            # The assistant sees the earlier chat, so follow-up questions work.
            history = [{"role": m["role"], "content": m["content"]}
                       for m in st.session_state.messages]
            with st.chat_message("assistant"):
                st.caption(f"Answered by: {name}")
                reply = st.write_stream(answer(name, question, history))
            st.session_state.messages.append(
                {"role": "user", "content": question})
            st.session_state.messages.append(
                {"role": "assistant", "content": reply, "assistant": name})
    except Exception as error:
        st.error(f"Could not reach the model. Is Ollama running? ({error})")
