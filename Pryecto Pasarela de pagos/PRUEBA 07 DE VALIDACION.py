import tkinter as tk        #Importamos la libreria tkinter y sus herramientas
from tkinter import messagebox #Importamos las ventanas emergente
from datetime import datetime  #importamos la herramienta datetime para trabajar con fechas y horas.

#utilizare este diccionario como "base de datos"
usuarios = {
    "Juan": {"tarjeta": "1111", "exp": "12/26", "cvv": "123", "saldo": 2000, "historial": []},
    "Maria": {"tarjeta": "2222", "exp": "11/25", "cvv": "456", "saldo": 300, "historial": []},
    "Carlos": {"tarjeta": "3333", "exp": "01/27", "cvv": "789", "saldo": 3000, "historial": []},
    "Ana": {"tarjeta": "4444", "exp": "05/24", "cvv": "321", "saldo": 150, "historial": []},
    "Luis": {"tarjeta": "5555", "exp": "09/28", "cvv": "654", "saldo": 700, "historial": []}
}

productos = {
    "Laptop": 3000,
    "Mouse": 100,
    "Teclado": 200,  #Diccionario de productos Guarda los productos y su valor
    "Monitor": 1000,
    "Audifonos": 250
}

carrito = []   #Lista vacia para guardar los productor agregados

# FUNCIONES

def agregar_producto():             #Funcion agregar producto
    producto = producto_var.get()   #obtenemos el producto seleccionado en el menu.
    precio = productos[producto]    #Busca el precio en el diccionario.

    if precio >= 1000:              #Si el precio >= 1000 se aplica descuento
        precio *= 0.9

    carrito.append((producto, precio))  #Agregamos el producto al carrito.
    actualizar_lista()

def eliminar_producto():            #Funcion eliminar producto
    try:                                        #Try y except
        seleccion = lista.curselection()[0]     #Obtenemos que producto seleccion el usuario.
        carrito.pop(seleccion)                  #Quita ese producto del carrito.
        actualizar_lista()
    except:
        messagebox.showerror("Error", "Selecciona un producto")  #except

def actualizar_lista():                                 #Funcion actualizar lista
    lista.delete(0, tk.END)                             #Borra lo que habia 
    for p in carrito:                                   #Recorre el carrito
        lista.insert(tk.END, f"{p[0]} - Q{p[1]:.2f}")   #Inserta el producto en pantalla (Mouse - Q100.00)

def calcular_total():
    return sum(p[1] for p in carrito)                   #Sumamos precio del carito.   #esto investigar mas

def validar_pago():                                     #Se ejecuta cuando presionan pagar
    nombre = usuario_var.get()                          #Obtenemos usuario
    tarjeta = entry_tarjeta.get()                       #obtenemos los datos
    fecha = entry_fecha.get()
    cvv = entry_cvv.get()

    datos = usuarios[nombre]                            #Buscamos informacion real del usuario

    if tarjeta != datos["tarjeta"]:                             #Compara las tarjeta ingresadas vs las registradas
        messagebox.showerror("Error", "Tarjeta incorrecta")
        return

    if cvv != datos["cvv"]:
        messagebox.showerror("Error", "CVV incorrecto")
        return

    try:
        if datetime.strptime(fecha, "%m/%y") < datetime.now():  #convierte texto a fecha 12/26 y luego compara
            messagebox.showerror("Error", "Tarjeta vencida")
            return
    except:
        messagebox.showerror("Error", "Formato inválido")
        return

    total = calcular_total()        #Pasa los valores de el calculo total a la variable total.

    if total == 0:
        messagebox.showerror("Error", "Carrito vacío") #Validaciones carrito vacio no deje pagar
        return

    if total > datos["saldo"]:
        messagebox.showerror("Rechazado", "Fondos insuficientes") #compara si el monto es mayor a el salfo de la tarjeta
    else:
        datos["saldo"] -= total  #Caso contrario se le descuenta

        # AQUÍ ESTÁ EL ARREGLO DEL HISTORIAL
        registro = f"{nombre} - Q{total:.2f} - {datetime.now().strftime('%d/%m/%Y %H:%M')}" #crea texto de compra guarda nombnre total y fecha
        datos["historial"].append(registro)                                                 #Guarda los datos

        messagebox.showinfo("Aprobado", f"Pago exitoso\nSaldo: Q{datos['saldo']:.2f}")      #muestra el mensaje 
        carrito.clear()                                                                     #limpia el carrito tras pagar
        actualizar_lista()

def ver_historial():                                                #Ver historial
    historial = usuarios[usuario_var.get()]["historial"]
    if not historial:
        messagebox.showinfo("Historial", "Sin registros")
    else:
        messagebox.showinfo("Historial", "\n".join(historial))

# -------------------------------
# INTERFAZ
# -------------------------------
ventana = tk.Tk()                      #creamos la ventana
ventana.title("Sistema de Pago :)")    #Titulo
ventana.geometry("400x550")            #Dimensiones
ventana.config(bg="#1e1e2f")        #color de fondo

frame = tk.Frame(ventana, bg="#1e1e2f")   #Contenedor donde van widgets
frame.pack(padx=30, pady=20)

def label(txt):                             #funcion para no reetir codigo. Crea titulos como  usario, tarjeta , cvv
    return tk.Label(frame, text=txt, bg="#1e1e2f", fg="white", font=("Arial", 12, "bold")) #bk color de fondo #codigo hexa, 
                                                                                              #Fg foreground color del texto #Font fuente.
# Usuario
label("Usuario").pack(anchor="w")                               #label usuario.pack lo coloca en pantalla . pack W lo coloca y lo alinea a la izquierda
usuario_var = tk.StringVar(value="Juan")            #Guarda valor seleccionado. String var guarda texto dinamicamente
tk.OptionMenu(frame, usuario_var, *usuarios.keys()).pack(pady=3)    #Menu desplegable
                                                                    #.keys Obtiene las claves del diccionario Juan, Maria, Carlos
                                                                    # * sirve para desempaguetar "Juan", "Maria", "Carlos"
                                                                    # Pady espacio horizontal 
# Tarjeta
label("Número de Tarjeta").pack(anchor="w")                         #Label muestra tarjeta 
entry_tarjeta = tk.Entry(frame, font=("Arial", 12), width=30)       #Caja de texto.
entry_tarjeta.pack(pady=3)

# Fecha
label("Expiración (MM/YY)").pack(anchor="w")
entry_fecha = tk.Entry(frame, font=("Arial", 12), width=30)
entry_fecha.pack(pady=3)

# CVV
label("CVV").pack(anchor="w")
entry_cvv = tk.Entry(frame, show="*", font=("Arial", 12), width=30) #show oculta carcteres del CVV.
entry_cvv.pack(pady=3)

# Productos
label("Productos").pack(anchor="w")
producto_var = tk.StringVar(value="Laptop")
tk.OptionMenu(frame, producto_var, *productos.keys()).pack(pady=3)

tk.Button(frame, text="Agregar", bg="#4CAF50", fg="white",  #Botones
          command=agregar_producto).pack(pady=5)              #Hace que el boton ejecute la funcion.

tk.Button(frame, text="Eliminar", bg="#f44336", fg="white",
          command=eliminar_producto).pack(pady=5)

# Lista
lista = tk.Listbox(frame, height=8, width=35)       #Lista visual del carrito
lista.pack(pady=10)

# Botones
tk.Button(frame, text="Pagar", bg="#2196F3", fg="white",
          command=validar_pago).pack(pady=5)

tk.Button(frame, text="Historial", bg="#9C27B0", fg="white",
          command=ver_historial).pack(pady=5)

ventana.mainloop()              #Mantiene la ventana abierta.