import tkinter as tk
from tkinter import ttk, messagebox

class App:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio
        self.root.title("Registro de Visitantes")

        # Campos
        tk.Label(root, text="Cédula").grid(row=0, column=0)
        self.cedula = tk.Entry(root)
        self.cedula.grid(row=0, column=1)

        tk.Label(root, text="Nombre").grid(row=1, column=0)
        self.nombre = tk.Entry(root)
        self.nombre.grid(row=1, column=1)

        tk.Label(root, text="Motivo").grid(row=2, column=0)
        self.motivo = tk.Entry(root)
        self.motivo.grid(row=2, column=1)

        # Botones
        tk.Button(root, text="Registrar", command=self.registrar).grid(row=3, column=0)
        tk.Button(root, text="Eliminar", command=self.eliminar).grid(row=3, column=1)
        tk.Button(root, text="Limpiar", command=self.limpiar_campos).grid(row=3, column=2)

        # Tabla
        self.tabla = ttk.Treeview(root, columns=("Cedula", "Nombre", "Motivo"), show="headings")
        self.tabla.heading("Cedula", text="Cédula")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Motivo", text="Motivo")
        self.tabla.grid(row=4, column=0, columnspan=3)

        self.actualizar_tabla()

    def registrar(self):
        if self.servicio.registrar(self.cedula.get(), self.nombre.get(), self.motivo.get()):
            messagebox.showinfo("Éxito", "Visitante registrado")
            self.actualizar_tabla()
            self.limpiar_campos()
        else:
            messagebox.showwarning("Error", "Campos vacíos")

    def eliminar(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Error", "Seleccione un registro")
            return
        
        cedula = self.tabla.item(seleccion[0])["values"][0]
        if self.servicio.eliminar(cedula):
            messagebox.showinfo("Éxito", "Eliminado correctamente")
            self.actualizar_tabla()

    def limpiar_campos(self):
        self.cedula.delete(0, tk.END)
        self.nombre.delete(0, tk.END)
        self.motivo.delete(0, tk.END)

    def actualizar_tabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        for v in self.servicio.obtener_todos():
            self.tabla.insert("", tk.END, values=(v.cedula, v.nombre, v.motivo))
