import streamlit as st
import sqlite3
import pandas as pd

# Nombre de la base de datos
DB_NAME = "bd_nube.db"

# Inicializar la base de datos
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS personas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Nombre TEXT NOT NULL,
            Apellido TEXT NOT NULL,
            Edad INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# Título de la app
st.title("Gestor de Personas - Accesible desde cualquier lugar")

# Formulario para agregar
with st.form("agregar_persona"):
    nombre = st.text_input("Nombre", placeholder="Ej: Juan")
    apellido = st.text_input("Apellido", placeholder="Ej: Pérez")
    edad = st.number_input("Edad", min_value=18, max_value=100, step=1)
    submitted = st.form_submit_button("Agregar")

    if submitted and nombre and apellido:
        conn = sqlite3.connect(DB_NAME)
        conn.execute("INSERT INTO personas (Nombre, Apellido, Edad) VALUES (?, ?, ?)", 
                     (nombre, apellido, edad))
        conn.commit()
        conn.close()
        st.success(f"{nombre} {apellido} agregado.")

# Mostrar todos los registros
st.subheader("Personas registradas")
conn = sqlite3.connect(DB_NAME)
df = pd.read_sql("SELECT Nombre, Apellido, Edad FROM personas ORDER BY Nombre", conn)
conn.close()

if not df.empty:
    st.dataframe(df, use_container_width=True, hide_index=True)
else:
    st.info("Aún no hay personas registradas.")