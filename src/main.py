import tkinter as tk
from time import strftime


def actualizar_hora() -> None:
    hora_actual = strftime("%H:%M:%S")
    etiqueta_hora.config(text=hora_actual)
    etiqueta_hora.after(1000, actualizar_hora)


ventana = tk.Tk()
ventana.title("Digital Clock")
ventana.geometry("500x200")
ventana.resizable(False, False)

etiqueta_hora = tk.Label(
    ventana,
    font=("Arial", 48, "bold"),
    bg="black",
    fg="cyan",
    padx=20,
    pady=20
)
etiqueta_hora.pack(expand=True, fill="both")

actualizar_hora()
ventana.mainloop()