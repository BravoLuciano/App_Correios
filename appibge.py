import streamlit as st
import pyodbc
import pandas as pd
import bcrypt
import plotly.express as px

conn_str = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=ECFP501D1371321;"
    "DATABASE=bd_teste;"
    "Trusted_Connection=yes;"
)

# =========================
# VERIFICAR LOGIN NO BANCO
# =========================
def check_login(usuario, senha):
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT senha_hash FROM dbo.Usuarios WHERE usuario = ?",
        usuario
    )

    row = cursor.fetchone()
    conn.close()

    if row:
        senha_hash = row[0].encode()
        return bcrypt.checkpw(senha.encode(), senha_hash)

    return False

# =========================
# LOGIN
# =========================
def login():
    st.title("🔐 Login Seguro")

    user = st.text_input("Usuário")
    pwd = st.text_input("Senha", type="password")

    if st.button("Entrar"):
        if check_login(user, pwd):
            st.session_state["logado"] = True
            st.success("Login realizado com sucesso!")
        else:
            st.error("Usuário ou senha inválidos")

# =========================
# DADOS
# =========================
def get_data():
    conn = pyodbc.connect(conn_str)
    df = pd.read_sql("SELECT sigla, nome FROM dbo.Estados", conn)
    conn.close()
    return df

# =========================
# DASHBOARD
# =========================
def dashboard():
    st.title("📊 Dashboard IBGE")

    df = get_data()

    sigla = st.selectbox("Filtrar sigla", ["Todos"] + list(df["sigla"].unique()))

    if sigla != "Todos":
        df = df[df["sigla"] == sigla]

    st.metric("Total", len(df))
    st.dataframe(df)

    fig = px.bar(df, x="sigla", y=df.groupby("sigla")["sigla"].transform("count"))
    st.plotly_chart(fig, use_container_width=True)

# =========================
# CONTROLE DE SESSÃO
# =========================
if "logado" not in st.session_state:
    st.session_state["logado"] = False

if not st.session_state["logado"]:
    login()
else:
    dashboard()