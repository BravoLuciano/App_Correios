import tkinter as tk
from tkinter import ttk, messagebox
import pyodbc

# ==================================
# CONEXÃO SQL SERVER
# ==================================

conexao = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=EmpresaDB;"
    "Trusted_Connection=yes;"
)

cursor = conexao.cursor()

# ==================================
# LOGIN
# ==================================

def login():

    usuario = txt_usuario.get()
    senha = txt_senha.get()

    sql = """
    SELECT Tipo
    FROM Usuarios
    WHERE Usuario=? AND Senha=?
    """

    cursor.execute(sql, (usuario, senha))

    resultado = cursor.fetchone()

    if resultado:

        tipo = resultado[0]

        tela_login.destroy()

        if tipo == "Diretoria":
            tela_diretoria()

        else:
            tela_estagiario()

    else:
        messagebox.showerror(
            "Erro",
            "Usuário inválido"
        )

# ==================================
# ESTAGIÁRIO
# ==================================

def tela_estagiario():

    janela = tk.Tk()

    janela.title("Estagiário")
    janela.geometry("400x300")

    tk.Label(janela, text="Nome").pack()

    txt_nome = tk.Entry(janela, width=40)
    txt_nome.pack()

    tk.Label(janela, text="Email").pack()

    txt_email = tk.Entry(janela, width=40)
    txt_email.pack()

    def salvar():

        sql = """
        INSERT INTO Estagiarios
        (Nome, Email)
        VALUES (?, ?)
        """

        cursor.execute(
            sql,
            (
                txt_nome.get(),
                txt_email.get()
            )
        )

        conexao.commit()

        messagebox.showinfo(
            "Sucesso",
            "Cadastrado!"
        )

        txt_nome.delete(0, tk.END)
        txt_email.delete(0, tk.END)

    tk.Button(
        janela,
        text="Salvar",
        command=salvar,
        bg="green",
        fg="white"
    ).pack(pady=20)

    janela.mainloop()

# ==================================
# DIRETORIA
# ==================================

def tela_diretoria():

    janela = tk.Tk()

    janela.title("Diretoria")
    janela.geometry("700x500")

    tk.Label(janela, text="Nome").pack()

    txt_nome = tk.Entry(janela, width=40)
    txt_nome.pack()

    tk.Label(janela, text="Email").pack()

    txt_email = tk.Entry(janela, width=40)
    txt_email.pack()

    tabela = ttk.Treeview(
        janela,
        columns=("ID", "Nome", "Email"),
        show="headings"
    )

    tabela.heading("ID", text="ID")
    tabela.heading("Nome", text="Nome")
    tabela.heading("Email", text="Email")

    tabela.pack(fill="both", expand=True)

    # ==========================
    # CARREGAR DADOS
    # ==========================

    def carregar():

        for item in tabela.get_children():
            tabela.delete(item)

        cursor.execute(
            "SELECT * FROM Estagiarios"
        )

        dados = cursor.fetchall()

        for linha in dados:
            tabela.insert(
                "",
                tk.END,
                values=linha
            )

    carregar()

    # ==========================
    # SALVAR
    # ==========================

    def salvar():

        sql = """
        INSERT INTO Estagiarios
        (Nome, Email)
        VALUES (?, ?)
        """

        cursor.execute(
            sql,
            (
                txt_nome.get(),
                txt_email.get()
            )
        )

        conexao.commit()

        carregar()

    # ==========================
    # EDITAR
    # ==========================

    def editar():

        item = tabela.selection()

        if not item:
            return

        valores = tabela.item(
            item,
            "values"
        )

        id_registro = valores[0]

        sql = """
        UPDATE Estagiarios
        SET Nome=?, Email=?
        WHERE Id=?
        """

        cursor.execute(
            sql,
            (
                txt_nome.get(),
                txt_email.get(),
                id_registro
            )
        )

        conexao.commit()

        carregar()

    # ==========================
    # EXCLUIR
    # ==========================

    def excluir():

        item = tabela.selection()

        if not item:
            return

        valores = tabela.item(
            item,
            "values"
        )

        id_registro = valores[0]

        sql = """
        DELETE FROM Estagiarios
        WHERE Id=?
        """

        cursor.execute(
            sql,
            (id_registro)
        )

        conexao.commit()

        carregar()

    # ==========================
    # SELECIONAR
    # ==========================

    def selecionar(event):

        item = tabela.selection()

        if item:

            valores = tabela.item(
                item,
                "values"
            )

            txt_nome.delete(0, tk.END)
            txt_nome.insert(0, valores[1])

            txt_email.delete(0, tk.END)
            txt_email.insert(0, valores[2])

    tabela.bind(
        "<<TreeviewSelect>>",
        selecionar
    )

    frame = tk.Frame(janela)

    frame.pack(pady=10)

    tk.Button(
        frame,
        text="Salvar",
        command=salvar,
        bg="green",
        fg="white",
        width=10
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        frame,
        text="Editar",
        command=editar,
        bg="orange",
        fg="white",
        width=10
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        frame,
        text="Excluir",
        command=excluir,
        bg="red",
        fg="white",
        width=10
    ).grid(row=0, column=2, padx=5)

    janela.mainloop()

# ==================================
# TELA LOGIN
# ==================================

tela_login = tk.Tk()

tela_login.title("Sistema Login")
tela_login.geometry("350x250")

tk.Label(
    tela_login,
    text="LOGIN",
    font=("Arial", 18, "bold")
).pack(pady=20)

tk.Label(
    tela_login,
    text="Usuário"
).pack()

txt_usuario = tk.Entry(
    tela_login,
    width=30
)

txt_usuario.pack()

tk.Label(
    tela_login,
    text="Senha"
).pack()

txt_senha = tk.Entry(
    tela_login,
    show="*",
    width=30
)

txt_senha.pack()

tk.Button(
    tela_login,
    text="Entrar",
    command=login,
    bg="blue",
    fg="white",
    width=15
).pack(pady=20)

tela_login.mainloop()