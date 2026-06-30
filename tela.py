import customtkinter as ctk
from tkinter import messagebox

from BancoDados import (
    pegar_todos_pontos,
    adicionar_ponto,
    excluir_ponto,
    calcular_total
)

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("dark-blue")


def tela_pontos():

    janela = ctk.CTk()

    janela.title("Estudo de Caso - Salário do Trabalhador")
    janela.geometry("700x700")
    janela.resizable(False, False)
    janela.configure(fg_color="#F4F7FA")

   

    topo = ctk.CTkFrame(
        janela,
        fg_color="#2563EB",
        corner_radius=18,
        height=90
    )

    topo.pack(fill="x", padx=20, pady=20)

    titulo = ctk.CTkLabel(
        topo,
        text="ESTUDO DE CASO\nCalcular Salário do Trabalhador",
        font=("Segoe UI", 22, "bold"),
        text_color="white"
    )

    titulo.pack(pady=18)

   
    formulario = ctk.CTkFrame(
        janela,
        fg_color="transparent"
    )

    formulario.pack(pady=10)

    ctk.CTkLabel(
        formulario,
        text="Funcionário",
        font=("Segoe UI", 15, "bold")
    ).pack(anchor="w")

    entrada_nome = ctk.CTkEntry(
        formulario,
        width=350,
        placeholder_text="Digite o nome do funcionário"
    )

    entrada_nome.pack(pady=(0,10))

    ctk.CTkLabel(
        formulario,
        text="Data",
        font=("Segoe UI",15,"bold")
    ).pack(anchor="w")

    entrada_data = ctk.CTkEntry(
        formulario,
        width=350,
        placeholder_text="dd/mm/aaaa"
    )

    entrada_data.pack(pady=(0,10))

    ctk.CTkLabel(
        formulario,
        text="Horas Trabalhadas",
        font=("Segoe UI",15,"bold")
    ).pack(anchor="w")

    entrada_horas = ctk.CTkEntry(
        formulario,
        width=350,
        placeholder_text="Ex: 8"
    )

    entrada_horas.pack(pady=(0,15))

   

    lista_frame = ctk.CTkScrollableFrame(
        janela,
        width=620,
        height=240,
        corner_radius=12
    )

    lista_frame.pack(pady=15)

  
    total_label = ctk.CTkLabel(
        janela,
        text="",
        font=("Segoe UI",17,"bold")
    )

    total_label.pack(pady=(10,5))

    salario_label = ctk.CTkLabel(
        janela,
        text="",
        font=("Segoe UI",20,"bold"),
        text_color="green"
    )

    salario_label.pack() 
    
    
    def atualizar_total():
        total = calcular_total()
        salario = total * 10

        total_label.configure(
            text=f"Total de Horas: {total:.1f} h"
        )

        salario_label.configure(
            text=f"Salário a Pagar: R$ {salario:.2f}"
        )

        return 


    def carregar():

        for widget in lista_frame.winfo_children():
            widget.destroy()

        registros = pegar_todos_pontos()

        if len(registros) == 0:

            ctk.CTkLabel(
                lista_frame,
                text="Nenhum registro cadastrado.",
                font=("Segoe UI", 15)
            ).pack(pady=20)

        else:

            cabecalho = ctk.CTkFrame(
                lista_frame,
                fg_color="#DCEBFF",
                corner_radius=10
            )

            cabecalho.pack(fill="x", padx=5, pady=(5, 10))

            ctk.CTkLabel(
                cabecalho,
                text="Funcionário",
                width=160,
                font=("Segoe UI", 14, "bold")
            ).pack(side="left", padx=5)

            ctk.CTkLabel(
                cabecalho,
                text="Data",
                width=120,
                font=("Segoe UI", 14, "bold")
            ).pack(side="left")

            ctk.CTkLabel(
                cabecalho,
                text="Horas",
                width=70,
                font=("Segoe UI", 14, "bold")
            ).pack(side="left")

            ctk.CTkLabel(
                cabecalho,
                text="Ação",
                width=100,
                font=("Segoe UI", 14, "bold")
            ).pack(side="right")

            for id_ponto, funcionario, data, horas in registros:

                linha = ctk.CTkFrame(
                    lista_frame,
                    fg_color="#F8FAFC",
                    corner_radius=10
                )

                linha.pack(fill="x", padx=5, pady=4)

                ctk.CTkLabel(
                    linha,
                    text=funcionario,
                    width=160,
                    anchor="w"
                ).pack(side="left", padx=5)

                ctk.CTkLabel(
                    linha,
                    text=data,
                    width=120
                ).pack(side="left")

                ctk.CTkLabel(
                    linha,
                    text=f"{horas} h",
                    width=70
                ).pack(side="left")

                ctk.CTkButton(
                    linha,
                    text="Excluir",
                    width=90,
                    fg_color="#DC2626",
                    hover_color="#B91C1C",
                    command=lambda i=id_ponto: remover(i)
                ).pack(side="right", padx=5)

        atualizar_total()


    def adicionar():

        nome = entrada_nome.get().strip()
        data = entrada_data.get().strip()
        horas = entrada_horas.get().strip()

        if nome == "":
            messagebox.showwarning(
                "Atenção",
                "Informe o nome do funcionário."
            )
            return

        if data == "":
            messagebox.showwarning(
                "Atenção",
                "Informe a data."
            )
            return

        if horas == "":
            messagebox.showwarning(
                "Atenção",
                "Informe as horas trabalhadas."
            )
            return

        try:
            horas = float(horas.replace(",", "."))

        except ValueError:

            messagebox.showerror(
                "Erro",
                "Digite um número válido."
            )

            return

        adicionar_ponto(
            nome,
            data,
            horas
        )

        entrada_nome.delete(0, "end")
        entrada_data.delete(0, "end")
        entrada_horas.delete(0, "end")

        carregar()


    def remover(id_ponto):

        resposta = messagebox.askyesno(
            "Confirmação",
            "Deseja excluir este registro?"
        )

        if resposta:

            excluir_ponto(id_ponto)

            carregar()    

    botao_adicionar = ctk.CTkButton(
        formulario,
        text="Adicionar Registro",
        width=220,
        height=40,
        corner_radius=10,
        font=("Segoe UI", 15, "bold"),
        fg_color="#2563EB",
        hover_color="#1D4ED8",
        command=adicionar
    )

    botao_adicionar.pack(pady=10)

   

    carregar()

   

    janela.mainloop()