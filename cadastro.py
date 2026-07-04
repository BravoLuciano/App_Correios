import pyodbc
import tkinter as tk
from tkinter import messagebox, ttk

# =========================
# CONEXÃO SQL SERVER
# =========================
def conectar():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=ECFP501D1371321;"
        "DATABASE=db_pai_filho;"
        "Trusted_Connection=yes;"
    )

# =========================
# CRUD
# =========================
def inserir(nome, email):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
    conn.commit()
    conn.close()

def atualizar(id, nome, email):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE usuarios SET nome=?, email=? WHERE id=?", (nome, email, id))
    conn.commit()
    conn.close()

def deletar(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM usuarios WHERE id=?", (id,))
    conn.commit()
    conn.close()

def listar():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    dados = cursor.fetchall()
    conn.close()
    return dados

# =========================
# INTERFACE
# =========================
root = tk.Tk()
root.title("Cadastro de Usuários")
root.geometry("650x450")
root.configure(bg="#2c2f33")

tk.Label(
    root,
    text="Sistema de Cadastro",
    font=("Arial", 18, "bold"),
    fg="white",
    bg="#2c2f33"
).pack(pady=10)

# =========================
# CAMPOS (SEM ID)
# =========================
frame = tk.Frame(root, bg="#2c2f33")
frame.pack(pady=10)

tk.Label(frame, text="Nome:", fg="white", bg="#2c2f33").grid(row=0, column=0)
entry_nome = tk.Entry(frame, width=30)
entry_nome.grid(row=0, column=1, padx=5)

tk.Label(frame, text="Email:", fg="white", bg="#2c2f33").grid(row=1, column=0)
entry_email = tk.Entry(frame, width=30)
entry_email.grid(row=1, column=1, padx=5)

# =========================
# FUNÇÕES
# =========================
def limpar():
    entry_nome.delete(0, tk.END)
    entry_email.delete(0, tk.END)

def cadastrar():
    if entry_nome.get() == "" or entry_email.get() == "":
        messagebox.showwarning("Aviso", "Preencha todos os campos")
        return
    inserir(entry_nome.get(), entry_email.get())
    listar_tabela()
    limpar()

def pegar_selecionado():
    selecionado = tree.focus()
    if not selecionado:
        return None
    valores = tree.item(selecionado, "values")
    return valores

def editar():
    dados = pegar_selecionado()
    if not dados:
        messagebox.showwarning("Aviso", "Selecione um usuário na tabela")
        return

    id = dados[0]
    atualizar(id, entry_nome.get(), entry_email.get())
    listar_tabela()
    limpar()

def remover():
    dados = pegar_selecionado()
    if not dados:
        messagebox.showwarning("Aviso", "Selecione um usuário na tabela")
        return

    id = dados[0]
    deletar(id)
    listar_tabela()

def listar_tabela():
    for i in tree.get_children():
        tree.delete(i)

    for row in listar():
        tree.insert("", "end", values=(row.id, row.nome, row.email))

# =========================
# BOTÕES
# =========================
btn_frame = tk.Frame(root, bg="#2c2f33")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Cadastrar", command=cadastrar, bg="#28a745", fg="white", width=12).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Atualizar", command=editar, bg="#007bff", fg="white", width=12).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Deletar", command=remover, bg="#dc3545", fg="white", width=12).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Listar", command=listar_tabela, bg="#ffc107", fg="black", width=12).grid(row=0, column=3, padx=5)
tk.Button(btn_frame, text="Sair", command=root.quit, bg="gray", fg="white", width=12).grid(row=0, column=4, padx=5)

# =========================
# TABELA
# =========================
tree = ttk.Treeview(root, columns=("ID", "Nome", "Email"), show="headings")
tree.heading("ID", text="ID")
tree.heading("Nome", text="Nome")
tree.heading("Email", text="Email")
tree.pack(fill="both", expand=True, pady=20)

listar_tabela()

root.mainloop()