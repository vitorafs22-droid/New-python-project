from BancoDados import criar_banco
from tela import tela_pontos
# import customtkinter as ctk



# import tkinter as tk

# from BancoDados import (
#         criar_banco,
#       pegar_todos_pontos,
#      excluir_ponto
#  )

# VALOR_HORA = 10


# def calcular_total():
#     pontos = pegar_todos_pontos()

#     total_horas = 0

#     for ponto in pontos:
#          total_horas += ponto[3]

#     salario = total_horas * VALOR_HORA

#     return total_horas, salario


# def atualizar_tela():
#     for widget in frame_pontos.winfo_children():
#         widget.destroy()

#     pontos = pegar_todos_pontos()

#     for ponto in pontos:
#         id_ponto = ponto[0]
#         data = ponto[1]
#         horas = ponto[2]

#         linha = tk.Frame(frame_pontos)
#         linha.pack(fill="x", pady=2)

#         texto = tk.Label(
#             linha,
#             text=f"{data} - {horas}h",
#             width=30,
#             anchor="w"
#         )
#         texto.pack(side="left")

#         botao = tk.Button(
#             linha,
#             text="Excluir",
#             bg="red",
#             fg="white",
#             command=lambda i=id_ponto: excluir_registro(i)
#         )
#         botao.pack(side="right")

#     horas, salario = calcular_total()

#     lbl_total.config(
#         text=f"Total de Horas: {horas:.1f}h\nSalário: R$ {salario:.2f}"
#     )


# def excluir_registro(id_ponto):
#     excluir_ponto(id_ponto)
#     atualizar_tela()


# def tela_pontos():
#     global janela
#     global frame_pontos
#     global lbl_total

#     janela = tk.Tk()

#     janela.title("Cálculo de Salário")
#     janela.geometry("500x400")

#     titulo = tk.Label(
#         janela,
#         text="Funcionário: João Silva",
#         font=("Arial", 14, "bold")
#     )
#     titulo.pack(pady=10)

#     frame_pontos = tk.Frame(janela)
#     frame_pontos.pack(fill="both", expand=True)

#     lbl_total = tk.Label(
#         janela,
#         font=("Arial", 12)
#     )
#     lbl_total.pack(pady=10)

#     atualizar_tela()

#     janela.mainloop()


#     criar_banco()
#     tela_pontos()

# def main():
#     global root
#     ctk.set_appearance_mode("dark")
#     ctk.set_default_color_theme("blue")
#     root = ctk.CTk()
#     root.title("Share Products")
#     root.geometry("800x600")
#     root.mainloop()



def main():
    tela_pontos()

    criar_banco()




if __name__ == "__main__":
    main()