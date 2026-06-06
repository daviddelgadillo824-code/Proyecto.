import tkinter as tk
from tkinter import ttk, messagebox
from monitor import *

# -------------------------
# FUNCIONES DE INTERFAZ
# -------------------------

def actualizar_dashboard():

    estado_maestro.config(
        text="🟢 CONECTADO" if probar_maestro() else "🔴 DESCONECTADO"
    )

    estado_esclavo.config(
        text="🟢 CONECTADO" if esclavo_activo else "🔴 DESCONECTADO"
    )

    lbl_maestro.config(
        text=f"Registros Maestro: {contar_maestro()}"
    )

    lbl_esclavo.config(
        text=f"Registros Esclavo: {contar_esclavo()}"
    )

    if verificar_integridad():
        lbl_integridad.config(
            text="✓ Réplica consistente"
        )
    else:
        lbl_integridad.config(
            text="✗ Réplica inconsistente"
        )

    cargar_tablas()
    cargar_logs()

    ventana.after(2000, actualizar_dashboard)


def agregar():

    nombre = txt_nombre.get()
    precio = txt_precio.get()
    stock = txt_stock.get()

    if not nombre:
        messagebox.showwarning(
            "Aviso",
            "Ingrese un nombre"
        )
        return

    try:

        agregar_producto(
            nombre,
            float(precio),
            int(stock)
        )

        txt_nombre.delete(0, tk.END)
        txt_precio.delete(0, tk.END)
        txt_stock.delete(0, tk.END)

        cargar_tablas()

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


def sincronizar_gui():

    if sincronizar():

        lbl_sync.config(
            text="Última sincronización realizada"
        )

        messagebox.showinfo(
            "Replicación",
            "Sincronización exitosa"
        )

    else:

        messagebox.showerror(
            "Error",
            "Nodo esclavo desconectado"
        )


def desconectar():

    desconectar_esclavo()

    messagebox.showwarning(
        "Nodo",
        "Esclavo desconectado"
    )


def reconectar():

    reconectar_esclavo()

    messagebox.showinfo(
        "Nodo",
        "Esclavo reconectado"
    )


def verificar():

    if verificar_integridad():

        messagebox.showinfo(
            "Integridad",
            "La réplica es consistente"
        )

    else:

        messagebox.showwarning(
            "Integridad",
            "La réplica NO coincide"
        )


def cargar_tablas():

    for item in tabla_maestro.get_children():
        tabla_maestro.delete(item)

    for item in tabla_esclavo.get_children():
        tabla_esclavo.delete(item)

    for fila in obtener_maestro():
        tabla_maestro.insert(
            "",
            tk.END,
            values=fila
        )

    for fila in obtener_esclavo():
        tabla_esclavo.insert(
            "",
            tk.END,
            values=fila
        )


def cargar_logs():

    txt_logs.delete(
        1.0,
        tk.END
    )

    for log in obtener_logs():
        txt_logs.insert(
            tk.END,
            log + "\n"
        )


# -------------------------
# VENTANA
# -------------------------

ventana = tk.Tk()

ventana.title(
    "Monitor de Replicación Maestro-Esclavo"
)

ventana.geometry("1400x850")

# -------------------------
# TITULO
# -------------------------

titulo = tk.Label(
    ventana,
    text="MONITOR DE REPLICACIÓN MAESTRO - ESCLAVO",
    font=("Segoe UI", 18, "bold")
)

titulo.pack(pady=10)

# -------------------------
# DASHBOARD
# -------------------------

frame_dashboard = tk.Frame(ventana)
frame_dashboard.pack(fill="x")

estado_maestro = tk.Label(
    frame_dashboard,
    text="",
    font=("Segoe UI", 12, "bold")
)

estado_maestro.grid(row=0, column=0, padx=20)

estado_esclavo = tk.Label(
    frame_dashboard,
    text="",
    font=("Segoe UI", 12, "bold")
)

estado_esclavo.grid(row=0, column=1, padx=20)

lbl_maestro = tk.Label(
    frame_dashboard,
    text=""
)

lbl_maestro.grid(row=1, column=0)

lbl_esclavo = tk.Label(
    frame_dashboard,
    text=""
)

lbl_esclavo.grid(row=1, column=1)

lbl_integridad = tk.Label(
    frame_dashboard,
    text="",
    font=("Segoe UI", 11, "bold")
)

lbl_integridad.grid(
    row=0,
    column=2,
    padx=20
)

lbl_sync = tk.Label(
    frame_dashboard,
    text="Sin sincronizar"
)

lbl_sync.grid(
    row=1,
    column=2
)

# -------------------------
# FORMULARIO
# -------------------------

frame_form = tk.LabelFrame(
    ventana,
    text="Insertar datos en MAESTRO"
)

frame_form.pack(
    fill="x",
    padx=10,
    pady=10
)

tk.Label(
    frame_form,
    text="Nombre"
).grid(row=0, column=0)

txt_nombre = tk.Entry(frame_form)
txt_nombre.grid(row=0, column=1)

tk.Label(
    frame_form,
    text="Precio"
).grid(row=0, column=2)

txt_precio = tk.Entry(frame_form)
txt_precio.grid(row=0, column=3)

tk.Label(
    frame_form,
    text="Stock"
).grid(row=0, column=4)

txt_stock = tk.Entry(frame_form)
txt_stock.grid(row=0, column=5)

tk.Button(
    frame_form,
    text="Agregar al Maestro",
    command=agregar
).grid(
    row=0,
    column=6,
    padx=10
)

# -------------------------
# BOTONES
# -------------------------

frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)

tk.Button(
    frame_botones,
    text="Sincronizar Maestro ➜ Esclavo",
    command=sincronizar_gui,
    width=30
).grid(row=0, column=0, padx=5)

tk.Button(
    frame_botones,
    text="Verificar Integridad",
    command=verificar,
    width=20
).grid(row=0, column=1, padx=5)

tk.Button(
    frame_botones,
    text="Simular Caída",
    command=desconectar,
    width=20
).grid(row=0, column=2, padx=5)

tk.Button(
    frame_botones,
    text="Recuperar Esclavo",
    command=reconectar,
    width=20
).grid(row=0, column=3, padx=5)

# -------------------------
# TABLAS
# -------------------------

frame_tablas = tk.Frame(ventana)
frame_tablas.pack(fill="both", expand=True)

# Maestro

tk.Label(
    frame_tablas,
    text="NODO MAESTRO",
    font=("Segoe UI", 12, "bold")
).grid(row=0, column=0)

tabla_maestro = ttk.Treeview(
    frame_tablas,
    columns=("id", "nombre", "precio", "stock"),
    show="headings",
    height=12
)

for col in ("id", "nombre", "precio", "stock"):
    tabla_maestro.heading(col, text=col)

tabla_maestro.grid(
    row=1,
    column=0,
    padx=10
)

# Esclavo

tk.Label(
    frame_tablas,
    text="NODO ESCLAVO",
    font=("Segoe UI", 12, "bold")
).grid(row=0, column=1)

tabla_esclavo = ttk.Treeview(
    frame_tablas,
    columns=("id", "nombre", "precio", "stock"),
    show="headings",
    height=12
)

for col in ("id", "nombre", "precio", "stock"):
    tabla_esclavo.heading(col, text=col)

tabla_esclavo.grid(
    row=1,
    column=1,
    padx=10
)

# -------------------------
# LOGS
# -------------------------

frame_logs = tk.LabelFrame(
    ventana,
    text="Logs de Replicación"
)

frame_logs.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

txt_logs = tk.Text(
    frame_logs,
    height=10
)

txt_logs.pack(
    fill="both",
    expand=True
)

# -------------------------
# INICIO
# -------------------------

actualizar_dashboard()

ventana.mainloop()