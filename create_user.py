import tkinter as tk
from tkinter import messagebox
import pyodbc
import bcrypt

conn_str = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=ECFP501D1371321;"
    "DATABASE=bd_teste;"
    "Trusted_Connection=yes;"
)

def criar_usuario():
    usuario = entry_usuario.get()
    senha = entry_senha.get()

    if not usuario or not senha:
        messagebox.showerror("Erro", "Preencha todos os campos")
        return

    try:
        # gera hash da senha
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

        messagebox.showinfo("Sucesso", "Usuário criado com sucesso!")

        entry_usuario.delete(0, tk.END)
        entry_senha.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror("Erro", str(e))


# =========================
# INTERFACE
# =========================
janela = tk.Tk()
janela.title("Cadastro de Usuários")
janela.geometry("300x200")

tk.Label(janela, text="Usuário").pack(pady=5)
entry_usuario = tk.Entry(janela)
entry_usuario.pack()

tk.Label(janela, text="Senha").pack(pady=5)
entry_senha = tk.Entry(janela, show="*")
entry_senha.pack()

tk.Button(janela, text="Criar Usuário", command=criar_usuario).pack(pady=20)

janela.mainloop()