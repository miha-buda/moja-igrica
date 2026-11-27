import streamlit as st
import random

st.title("🎮 Pogodi tajni broj!")
st.write("Računalo je zamislilo broj od 1 do 20.")
st.write("Pokušaj ga pogoditi!")

if "tajni_broj" not in st.session_state:
    st.session_state.tajni_broj = random.randint(1, 20)
    st.session_state.pokusaji = 0
    
if st.button("🔄 Igraj ponovno"):
    st.session_state.tajni_broj = random.randint(1, 20)
    st.session_state.pokusaji = 0
    st.rerun()

pogodak = st.number_input(
    "Unesi broj:",
    min_value=1,
    max_value=20,
    step=1
)

if st.button("Pogodi"):
    st.session_state.pokusaji += 1

    if pogodak == st.session_state.tajni_broj:
        st.success("BRAVO! Pogodio si tajni broj! 🎉")
        st.write(f"Broj pokušaja: {st.session_state.pokusaji}")
    elif pogodak > st.session_state.tajni_broj:
        st.warning("Previsoko! Pokušaj s manjim brojem.")
    else:
        st.info("Prenisko! Pokušaj s većim brojem.")
