import os
import sqlite3
import customtkinter as ctk

janela = tk.Tk()
janela.title("Janela Principal")
janela.geometry("300x200")
janela.configure(bg="#000000")
root = None
def main_window():
    main_tela = ctk.CTkLabel(
        root,
        text = "Estudos de Casos: Calcular Salário do Trabalhador",
        font = 0("Arial", 20, "bold"),
        ).pack(pady= 5)
   













def main():
    global root
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    root = ctk.CTk()
    root.title("Share Products")
    root.geometry("800x600")
    main_window()
    root.mainloop()

if __name__ == "__main__":
    main()