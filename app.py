
import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Dla mojej oficjalnej dziewczyny")

st.markdown("""
<style>
.stApp {
    background-color: black;
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stTextInput input {
    background-color: #111111;
    color: white;
    border: 1px solid white;
}
.stButton button {
    background-color: black;
    color: white;
    border: 1px solid white;
}
.stButton button:hover {
    background-color: #222222;
    color: white;
}
</style>
""", unsafe_allow_html=True)

plik = Path("odpowiedzi.txt")

if st.query_params.get("admin") == "1":
    st.title("Panel odpowiedzi")

    haslo_admin = st.text_input("hasło administratora", type="password")

    if "ADMIN_PASSWORD" in st.secrets and haslo_admin == st.secrets["ADMIN_PASSWORD"]:
        if plik.exists():
            st.download_button(
                "pobierz odpowiedzi.txt",
                data=plik.read_bytes(),
                file_name="odpowiedzi.txt",
                mime="text/plain"
            )
        else:
            st.write("brak odpowiedzi")
    elif haslo_admin:
        st.error("nieprawidłowe hasło")

    st.stop()

if "odblokowane" not in st.session_state:
    st.session_state.odblokowane = False

if "proby" not in st.session_state:
    st.session_state.proby = []

if "zapisane" not in st.session_state:
    st.session_state.zapisane = False

if not st.session_state.odblokowane:
    st.title("Dla mojej oficjalnej dziewczyny")

    if len(st.session_state.proby) < 3:
        st.write("hasło to twój wymarzony prezent na święta")
        st.write(f"próba {len(st.session_state.proby) + 1} z 3")

        with st.form("haslo", clear_on_submit=True):
            odpowiedz = st.text_input("wpisz odpowiedź")
            dalej = st.form_submit_button("dalej")

        if dalej:
            odpowiedz = odpowiedz.strip()

            if not odpowiedz:
                st.error("wpisz odpowiedź")
            elif odpowiedz.lower() in [x.lower() for x in st.session_state.proby]:
                st.error("wpisz coś innego")
            else:
                st.session_state.proby.append(odpowiedz)
                st.rerun()

        if st.session_state.proby:
            st.write("jesteś daleko od prawidłowej odpowiedzi")

    else:
        if not st.session_state.zapisane:
            try:
                with plik.open("a", encoding="utf-8") as f:
                    f.write("\n---\n")
                    for i, odp in enumerate(st.session_state.proby, 1):
                        f.write(f"Próba {i}: {odp}\n")

                st.session_state.zapisane = True
                st.rerun()
            except OSError:
                st.error("nie udało się zapisać odpowiedzi")
                st.stop()

        st.write("jesteś daleko od prawidłowej odpowiedzi")
        st.title("gratulacje")

        if st.button("dalej"):
            st.session_state.odblokowane = True
            st.rerun()

else:
    st.write("Zrobilam ci dzisiaj taka laurke mala mam nadzieje ze ci sie podoba")

    if "zdjecie" not in st.session_state:
        st.session_state.zdjecie = 1

    st.image(f"png/{st.session_state.zdjecie}.png", width="stretch")

    if st.session_state.zdjecie < 13:
        if st.button("KLIKNIJ TU!!!!!!!!!!", key="nastepne"):
            st.session_state.zdjecie += 1
            st.rerun()
