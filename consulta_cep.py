import customtkinter as ctk
import requests
import pyperclip
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

ESTADOS = {
    "AC":"Acre","AL":"Alagoas","AP":"Amapá","AM":"Amazonas",
    "BA":"Bahia","CE":"Ceará","DF":"Distrito Federal",
    "ES":"Espírito Santo","GO":"Goiás","MA":"Maranhão",
    "MT":"Mato Grosso","MS":"Mato Grosso do Sul",
    "MG":"Minas Gerais","PA":"Pará","PB":"Paraíba",
    "PR":"Paraná","PE":"Pernambuco","PI":"Piauí",
    "RJ":"Rio de Janeiro","RN":"Rio Grande do Norte",
    "RS":"Rio Grande do Sul","RO":"Rondônia","RR":"Roraima",
    "SC":"Santa Catarina","SP":"São Paulo","SE":"Sergipe",
    "TO":"Tocantins"
}


def preencher(campo, valor):
    campo.configure(state="normal")
    campo.delete(0, "end")
    campo.insert(0, valor)
    campo.configure(state="readonly")


def pesquisar(event=None):
    cep = entry_cep.get().replace("-", "").strip()

    if len(cep) != 8 or not cep.isdigit():
        messagebox.showwarning("Aviso", "Informe um CEP válido.")
        return

    try:
        resposta = requests.get(
            f"https://viacep.com.br/ws/{cep}/json/",
            timeout=5
        )

        dados = resposta.json()

        if "erro" in dados:
            messagebox.showerror("Erro", "CEP não encontrado.")
            return

        preencher(txt_cep, dados.get("cep", ""))
        preencher(txt_logradouro, dados.get("logradouro", ""))
        preencher(txt_bairro, dados.get("bairro", ""))
        preencher(txt_cidade, dados.get("localidade", ""))
        preencher(txt_estado, ESTADOS.get(dados.get("uf", ""), dados.get("uf", "")))
        preencher(txt_ddd, dados.get("ddd", ""))
        preencher(txt_ibge, dados.get("ibge", ""))

    except Exception as e:
        messagebox.showerror("Erro", str(e))


def copiar():
    texto = (
        f"{txt_logradouro.get()}, "
        f"{txt_bairro.get()}, "
        f"{txt_cidade.get()} - "
        f"{txt_estado.get()} - "
        f"CEP: {txt_cep.get()}"
    )

    pyperclip.copy(texto)
    messagebox.showinfo("Sucesso", "Endereço copiado para a área de transferência.")


app = ctk.CTk()
app.title("Consulta de CEP")
app.geometry("700x550")
app.resizable(False, False)

titulo = ctk.CTkLabel(
    app,
    text="📍 Consulta de Endereço por CEP",
    font=("Segoe UI", 24, "bold")
)
titulo.pack(pady=20)

topo = ctk.CTkFrame(app)
topo.pack(fill="x", padx=20)

entry_cep = ctk.CTkEntry(
    topo,
    width=200,
    placeholder_text="Digite o CEP"
)
entry_cep.grid(row=0, column=0, padx=10, pady=15)

entry_cep.bind("<Return>", pesquisar)

btn = ctk.CTkButton(
    topo,
    text="Pesquisar",
    width=120,
    command=pesquisar
)
btn.grid(row=0, column=1, padx=10)

resultado = ctk.CTkFrame(app)
resultado.pack(fill="both", expand=True, padx=20, pady=20)

campos = [
    ("CEP", "txt_cep"),
    ("Logradouro", "txt_logradouro"),
    ("Bairro", "txt_bairro"),
    ("Cidade", "txt_cidade"),
    ("Estado", "txt_estado"),
    ("DDD", "txt_ddd"),
    ("Código IBGE", "txt_ibge"),
]

widgets = {}

for i, (titulo_campo, nome) in enumerate(campos):
    lbl = ctk.CTkLabel(resultado, text=titulo_campo, font=("Segoe UI", 13, "bold"))
    lbl.grid(row=i, column=0, sticky="w", padx=15, pady=8)

    ent = ctk.CTkEntry(resultado, width=420, state="readonly")
    ent.grid(row=i, column=1, padx=10, pady=8)

    widgets[nome] = ent

txt_cep = widgets["txt_cep"]
txt_logradouro = widgets["txt_logradouro"]
txt_bairro = widgets["txt_bairro"]
txt_cidade = widgets["txt_cidade"]
txt_estado = widgets["txt_estado"]
txt_ddd = widgets["txt_ddd"]
txt_ibge = widgets["txt_ibge"]

ctk.CTkButton(
    app,
    text="📋 Copiar Endereço",
    command=copiar,
    width=220,
    height=40
).pack(pady=15)

app.mainloop()