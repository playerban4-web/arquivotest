VERSOES = [
    "[pre-classic] rd-132211-launcher.jar",
    "[pre-classic] rd-132328-launcher.jar",
    "[pre-classic] rd-160052-launcher.jar",
    "[pre-classic] rd-161348-launcher.jar",
    "[classic] c0.0.11a-launcher.jar",
    "[classic] c0.0.13a_03.jar",
    "[classic] c0.0.14a_08.jar",
    "[classic] c0.0.20a_01.jar",
    "[classic] c0.29.jar",
    "[classic] c0.30-c-1900.jar",
    "[classic] c0.30-s-1858.jar",
    "[indev] in-20091223-1459.jar",
    "[indev] in-20100104-2258.jar",
    "[indev] in-20100129-1452.jar",
    "[indev] in-20100214.jar",
    "[indev] in-20100223.jar",
]


def rodar_no_terminal():
    while True:
        print("\n=== OMNIARCHIVE LAUNCHER ===")
        for i, v in enumerate(VERSOES, start=1):
            print(f"{i}. {v}")
        print("0. Sair")

        escolha = input("\nDigite o número da versão: ").strip()
        if escolha == "0":
            print("Saindo...")
            break

        if escolha.isdigit():
            idx = int(escolha) - 1
            if 0 <= idx < len(VERSOES):
                print(f"\nSelecionado: {VERSOES[idx]}")
                print(
                    "Nota: No celular, este script apenas organiza a lista. "
                    "Para rodar o .jar de verdade, é preciso Java 8 + LWJGL no PC "
                    "ou um launcher de Minecraft Java para Android."
                )
            else:
                print("Número inválido.")
        else:
            print("Digite apenas um número.")


def rodar_janela():
    import tkinter as tk
    from tkinter import messagebox, ttk

    root = tk.Tk()
    root.title("Omniarchive Launcher")
    root.geometry("380x240")

    tk.Label(root, text="Omniarchive Launcher", font=("Arial", 14, "bold")).pack(pady=12)

    combo = ttk.Combobox(root, values=VERSOES, state="readonly", width=34)
    combo.pack(pady=8)
    combo.current(0)

    def ao_clicar():
        messagebox.showinfo(
            "Selecionado",
            f"Versão escolhida:\n{combo.get()}\n\n"
            "No celular, o script só gerencia a seleção; o jogo .jar exige ambiente Java desktop/LWJGL."
        )

    tk.Button(root, text="Selecionar", command=ao_clicar, width=16).pack(pady=16)
    root.mainloop()


if __name__ == "__main__":
    try:
        rodar_janela()
    except Exception as erro:
        print(f"Janela gráfica indisponível ({erro}). Abrindo no terminal...")
        rodar_no_terminal()
