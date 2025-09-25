from datetime import date
import tkinter as tk


class Cliente:
    
    def __init__(self, nombre, apellido1, apellido2, fecha_nac, domicilio):
        self.nombre = nombre
        self.apellido1 = apellido1
        self.apellido2 = apellido2
        self.fecha_nac = fecha_nac
        self.domicilio = domicilio


class Cuenta:
    def __init__(self, numero):
        self.numero = numero
        self.saldo = 1000
        self.movimientos = []  # Lista para almacenar los movimientos (abonos y cargos)

    def abonar(self, cant):
        self.saldo += cant
        # Registrar el movimiento de abono
        fecha = date.today()
        descripcion = f"Abono de {cant}"
        movimiento = Movimiento(fecha, descripcion, 0, cant, self.saldo)
        self.movimientos.append(movimiento)

    def cargar(self, cant):
        if self.saldo >= cant:
            self.saldo -= cant
            # Registrar el movimiento de cargo
            fecha = date.today()
            descripcion = f"Cargo de {cant}"
            movimiento = Movimiento(fecha, descripcion, cant, 0, self.saldo)
            self.movimientos.append(movimiento)
            return True
        else:
            return False


class Movimiento:
    # Definición del método o función constructora
    def __init__(self, fecha_mov, descripcion, cargo, abono, saldo):
        self.fecha_mov = fecha_mov
        self.descripcion = descripcion
        self.cargo = cargo
        self.abono = abono
        self.saldo = saldo


class EstadoCuenta:
    def __init__(self, cliente: Cliente, cuenta: Cuenta, fecha_ingreso: date):
        self.cliente = cliente
        self.cuenta = cuenta
        self.fecha_ingreso = fecha_ingreso

    def mostrar_movimientos(self):
        # Mostrar los movimientos almacenados en la cuenta
        movimientos_texto = "\n".join([f"{mov.fecha_mov} - {mov.descripcion} - Abono: {mov.abono} - Cargo: {mov.cargo} - Saldo: {mov.saldo}"
                                       for mov in self.cuenta.movimientos])
        return movimientos_texto


# Ventana Tkinter
ventana = tk.Tk()
ventana.title("Estado de Cuenta")
ventana.geometry("500x500")

# Se crea lo que se muestra en la ventana (label) y las entradas de texto (entry)
tk.Label(ventana, text="Nombre").place(x = 10, y = 0)
entry_nombre = tk.Entry(ventana)
entry_nombre.place(x = 10, y = 20)

tk.Label(ventana, text="Apellido Paterno").place(x = 10, y = 40 )
entry_ap1 = tk.Entry(ventana)
entry_ap1.place(x = 10, y = 60)

tk.Label(ventana, text="Apellido Materno").place(x = 10, y = 80)
entry_ap2 = tk.Entry(ventana)
entry_ap2.place(x = 10, y = 100)

tk.Label(ventana, text="Fecha Nacimiento").place(x = 10, y = 120)
entry_fnac = tk.Entry(ventana)
entry_fnac.place(x = 10, y = 140)

tk.Label(ventana, text="Domicilio").place(x = 10, y = 160)
entry_dom = tk.Entry(ventana)
entry_dom.place(x = 10, y = 180)

# Label para mostrar la información del cliente
label_info = tk.Label(ventana, text="", justify="left")
label_info.place(x = 10, y = 240)

# Función para guardar datos y mostrar en el Label
def crear_cliente():
    global cliente, cuenta
    nombre = entry_nombre.get()
    ap1 = entry_ap1.get()
    ap2 = entry_ap2.get()
    fnac = entry_fnac.get()
    dom = entry_dom.get()

    cliente = Cliente(nombre, ap1, ap2, fnac, dom)
    cuenta = Cuenta("12345")
    estado = EstadoCuenta(cliente, cuenta, date.today())

    # Mostrar en el label
    texto = (f"Cliente registrado:\n"
             f"Nombre: {cliente.nombre} {cliente.apellido1} {cliente.apellido2}\n"
             f"Nacimiento: {cliente.fecha_nac}\n"
             f"Domicilio: {cliente.domicilio}\n"
             f"Cuenta No: {cuenta.numero}\n"
             f"Saldo inicial: {cuenta.saldo}")
    label_info.config(text=texto)

# Función para realizar un abono
def abonar():
   
    cantidad = float(entry_abono.get())
    cuenta.abonar(cantidad)
    label_info.config(text="Abono realizado con éxito.")
    

# Función para realizar un cargo
def cargar():
    
    cantidad = float(entry_cargo.get())
    if cuenta.cargar(cantidad):
            label_info.config(text="Cargo realizado con éxito.")
    else:
            label_info.config(text="Saldo insuficiente para el cargo.")
   

# Mostrar estado de cuenta con movimientos
def mostrar_estado():
    
    estado = EstadoCuenta(Cliente, cuenta, date.today())
    movimientos = estado.mostrar_movimientos()
    label_info.config(text=movimientos)

# Entradas para abonos y cargos
tk.Label(ventana, text="Abono").pack()
entry_abono = tk.Entry(ventana)
entry_abono.pack()

tk.Label(ventana, text="Cargo").pack()
entry_cargo = tk.Entry(ventana)
entry_cargo.pack()

# Botones
tk.Button(ventana, text="Crear Cliente", command=crear_cliente).place(x=20,y=210)
tk.Button(ventana, text="Abonar", command=abonar).place(x=350,y=20)
tk.Button(ventana, text="Cargar", command=cargar).place(x=350,y=60)
tk.Button(ventana, text="Mostrar Estado de Cuenta", command=mostrar_estado).place(x = 320, y = 450)

ventana.mainloop()