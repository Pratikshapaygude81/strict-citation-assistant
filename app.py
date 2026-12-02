import streamlit as st 
from answer_generator import generate_answer
st.title("Strict-Citation Knowledge assistant")
st.write("Ask question based on the provided PDF document")

question=st.text_input("Enter your question")

if st.button("submit"):
    if question:
       with st.spinner("Generating answer......"):
           answer=generate_answer(question)
       st.subheader("Answer")
       st.write(answer)

    else:
        st.warning("please enter a question")