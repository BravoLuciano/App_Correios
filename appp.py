import streamlit as st
import pyodbc
import bcrypt
import pandas as pd
import plotly.express as px

# =========================
# CONEXÃO
# =========================
conn_str = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=ECFP501D1371321;"
    "DATABASE=bd_teste;"
    "Trusted_Connection=yes;"
)

# =========================
# LOGIN
# =========================
def autenticar(usuario, senha):
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT senha_hash FROM dbo.Usuarios WHERE usuario = ?",
        usuario
    )

    row = cursor.fetchone()
    conn.close()

    if row:
        return bcrypt.checkpw(senha.encode(), row[0].encode())

    return False


# =========================
# CRIAR USUÁRIO
# =========================
def criar_usuario(usuario, senha):
    senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt())

    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO dbo.Usuarios (usuario, senha_hash) VALUES (?, ?)",
        usuario,
        senha_hash.decode()
    )

    conn.commit()
    conn.close()


# =========================
# DADOS
# =========================
def get_data():
    conn = pyodbc.connect(conn_str)
    df = pd.read_sql("SELECT sigla, nome FROM dbo.Estados", conn)
    conn.close()
    return df


# =========================
# LOGIN UI
# =========================
def login():
    st.title("🔐 Login")

    user = st.text_input("Usuário")
    pwd = st.text_input("Senha", type="password")

    if st.button("Entrar"):
        if autenticar(user, pwd):
            st.session_state["logado"] = True
            st.session_state["user"] = user
        else:
            st.error("Login inválido")


# =========================
# CADASTRO DE USUÁRIO (ADMIN)
# =========================
def cadastro_usuario():
    st.title("👤 Criar Usuário")

    user = st.text_input("Novo usuário")
    pwd = st.text_input("Senha", type="password")

    if st.button("Criar"):
        criar_usuario(user, pwd)
        st.success("Usuário criado com sucesso!")


# =========================
# DASHBOARD
# =========================
def dashboard():
    st.title("📊 Dashboard IBGE")

    df = get_data()

    st.metric("Total de estados", len(df))

    st.dataframe(df)

    fig = px.bar(df, x="sigla", y=df.groupby("sigla")["sigla"].transform("count"))
    st.plotly_chart(fig, use_container_width=True)


# =========================
# APP PRINCIPAL (ROTEAMENTO)
# =========================
if "logado" not in st.session_state:
    st.session_state["logado"] = False

if not st.session_state["logado"]:
    login()
else:
    st.sidebar.title("Menu")

    menu = st.sidebar.selectbox(
        "Navegação",
        ["Dashboard", "Criar Usuário", "Sair"]
    )

    if menu == "Dashboard":
        dashboard()

    elif menu == "Criar Usuário":
        cadastro_usuario()

    elif menu == "Sair":
        st.session_state["logado"] = False