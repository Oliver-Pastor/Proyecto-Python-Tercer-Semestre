import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

class StremiLite:
    def __init__(self, root):
        self.root = root        #Guarda la ventana
        self.root.title("STREMI-O")
        self.root.geometry("680x550")
        self.root.configure(bg="#1a1a1a")

        self.user_val = "daniel"
        self.pass_val = "12345678"
        
        # Lista de favoritos
        self.favoritos = []
        # Estado de la pestaña actual
        self.pestana_actual = "todas"      
        
        # lista de película 
        # Si lo ejecutan las peliculas viene asociadas con su URL en local por la cual no las mostrara porque no tiene esas peliculas
        self.peliculas = [
            ("Aqui me quedo", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Aqui me Quedo Portada.jpg", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PELICULAS\Aqui me Quedo¡.mp4"),
            ("Otros 4 Litros", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Otros 4 litros Portada.jpg", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PELICULAS\Otros 4 Litros.mp4"),
            ("Yourname", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Yourname Portada.jpg", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PELICULAS\Yourname.mp4"),
            ("Una voz silenciosa", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Una voz silenciosa Portada.jpg", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PELICULAS\Una voz silenciosa.mp4"),
            ("Camino hacia el Terror 1", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Camino hacia el Terror 1.jpg", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PELICULAS\Camino Hacia el Terror 1.mp4"),
            ("El conjuro del más alla", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\El conjuro del más alla portada.jpg", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PELICULAS\El conjuro del más Alla.mp4"),
            ("El libro de la Vida", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\El libro de la vida portada.jpg", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PELICULAS\El libro de la vida.mp4"),
            ("Una pelicula de Huevos", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Una pelicula de huevos POrtada.jpg", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PELICULAS\Una pelicula de huevos.mp4"),
            ("El secreto de la calabaza magica", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\El secreto de la calabaza magica portada.jpg", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PELICULAS\El secreto de la Calabaza Magica.mp4"),
            ("Matilda", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Matilda Portada.jpg", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PELICULAS\Matilda La pelicula.mp4"),
            ("Avatar 1", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Avatar I.jpg", ""),
            ("Avengers Infinity War", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Avengers_ Infinty War.jpg", ""),
            ("Deadpool 1", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Deadpool I.jpg", ""),
            ("Avengers Endgame", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Avengers_Endgame.jpg", ""),
            ("Harry Potter", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Harry Potter.jpg", ""),
            ("No respires", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\No Respires.jpg", ""),
            ("Titanic", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\Titanic.jpg", ""),
            ("Venom", r"C:\Users\xdgam\OneDrive\Escritorio\STREMI-O\PORTADAS\VEnom.jpg", "")
        ]

        self.login_screen()

    def login_screen(self):    #Esta crea el login
        self.limpiar_pantalla()
        frame = tk.Frame(self.root, bg="#2d2d2d", padx=40, pady=40)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="STREMI-O", font=("Impact", 40), fg="#3b8ed0", bg="#2d2d2d").pack(pady=10)
        
        tk.Label(frame, text="Usuario:", fg="white", bg="#2d2d2d", font=("Arial", 10)).pack(anchor="w")
        self.ent_user = tk.Entry(frame, font=("Arial", 12), width=25)
        self.ent_user.pack(pady=5)

        tk.Label(frame, text="Contraseña:", fg="white", bg="#2d2d2d", font=("Arial", 10)).pack(anchor="w")
        self.ent_pass = tk.Entry(frame, font=("Arial", 12), width=25, show="*")
        self.ent_pass.pack(pady=5)

        tk.Button(frame, text="INGRESAR", command=self.validar, bg="#3b8ed0", fg="white", font=("Arial", 10, "bold"), width=20, height=2).pack(pady=20)

    def validar(self):
        if self.ent_user.get() == self.user_val and self.ent_pass.get() == self.pass_val:
            self.catalogo_screen()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")

    def catalogo_screen(self):
        self.limpiar_pantalla()
        
    
        header = tk.Frame(self.root, bg="#1a1a1a")
        header.pack(fill="x", pady=10)
        tk.Label(header, text="STREMI-O", font=("Impact", 30), fg="#3b8ed0", bg="#1a1a1a").pack()
        
        # Buscador
        self.busqueda = tk.Entry(header, font=("Arial", 14), width=35)
        self.busqueda.pack(pady=5)
        self.busqueda.bind("<KeyRelease>", lambda e: self.dibujar_peliculas())

        # --- Barra de Filtros (Todas / Favoritos) ---
        nav_bar = tk.Frame(self.root, bg="#1a1a1a")
        nav_bar.pack(fill="x", pady=5)
        
        self.btn_todas = tk.Button(nav_bar, text="TODAS LAS PELÍCULAS", font=("Arial", 10, "bold"), bg="#3b8ed0", fg="white", bd=0, padx=15, pady=5, command=lambda: self.cambiar_pestana("todas"))
        self.btn_todas.pack(side="left", padx=20)

        self.btn_favs = tk.Button(nav_bar, text="MIS FAVORITOS ⭐", font=("Arial", 10, "bold"), bg="#2d2d2d", fg="white", bd=0, padx=15, pady=5, command=lambda: self.cambiar_pestana("favoritos"))
        self.btn_favs.pack(side="left", padx=5)

        # --- Área de Desplazamiento Estabilizada (Scroll vertical de arriba a abajo) ---
        self.main_container = tk.Frame(self.root, bg="#1a1a1a")
        self.main_container.pack(fill="both", expand=True, padx=10, pady=5)

        self.canvas = tk.Canvas(self.main_container, bg="#1a1a1a", highlightthickness=0)
        self.canvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(self.main_container, orient="vertical", command=self.canvas.yview)
        scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=scrollbar.set)

        # Contenedor Grid interno
        self.grid_container = tk.Frame(self.canvas, bg="#1a1a1a")
        # El ancho del canvas se asocia para centrar de forma óptima las columnas
        self.canvas.create_window((420, 0), window=self.grid_container, anchor="n")

        # Ajuste dinámico del área de scroll al modificar contenido
        self.grid_container.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        
        # Soporte universal para la rueda del mouse (Scroll vertical)
        self.canvas.bind_all("<MouseWheel>", lambda e: self.canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

        self.dibujar_peliculas()

    def cambiar_pestana(self, tipo):
        self.pestana_actual = tipo
        if tipo == "todas":
            self.btn_todas.configure(bg="#3b8ed0")
            self.btn_favs.configure(bg="#2d2d2d")
        else:
            self.btn_todas.configure(bg="#2d2d2d")
            self.btn_favs.configure(bg="#3b8ed0")
        self.dibujar_peliculas()

    def toggle_favorito(self, nombre):
        if nombre in self.favoritos:
            self.favoritos.remove(nombre)
        else:
            self.favoritos.append(nombre)
        self.dibujar_peliculas()

    def dibujar_peliculas(self):
        # Limpiamos el contenedor antes de redibujar
        for widget in self.grid_container.winfo_children():
            widget.destroy()

        query = self.busqueda.get().lower()
        col, row = 0, 0

        for nombre, img_p, vid_p in self.peliculas:
            # Filtro 1: Barra de búsqueda
            if query not in nombre.lower():
                continue
            
            # Filtro 2: Pestaña de favoritos activa
            if self.pestana_actual == "favoritos" and nombre not in self.favoritos:
                continue

            # --- Crear Tarjeta de Película ---
            p_frame = tk.Frame(self.grid_container, bg="#2d2d2d", padx=10, pady=10)
            p_frame.grid(row=row, column=col, padx=15, pady=15)

            # Control de Portadas e Imágenes
            try:
                img_raw = Image.open(img_p)
                img_res = img_raw.resize((160, 230))
                photo = ImageTk.PhotoImage(img_res)
                img_lbl = tk.Label(p_frame, image=photo, bg="#2d2d2d")
                img_lbl.image = photo 
                img_lbl.pack()
            except:
                tk.Label(p_frame, text="IMAGEN\nNO ENCONTRADA", width=20, height=12, bg="#444", fg="white").pack()

            # Título de la película
            tk.Label(p_frame, text=nombre, font=("Arial", 10, "bold"), fg="white", bg="#2d2d2d", wraplength=150).pack(pady=5)
            
            # Contenedor de botones inferiores de acción
            btn_frame = tk.Frame(p_frame, bg="#2d2d2d")
            btn_frame.pack(fill="x", pady=2)

            # Botón Reproducir
            tk.Button(btn_frame, text="REPRODUCIR", bg="#27ae60", fg="white", font=("Arial", 9, "bold"),
                      command=lambda v=vid_p: os.startfile(v) if v else messagebox.showinfo("Aviso", "Esta película no tiene un video asignado.")).pack(side="left", expand=True, fill="x", padx=2)

            # Botón Dinámico de Favoritos (Estrella)
            es_fav = nombre in self.favoritos
            fav_text = "⭐" if es_fav else "☆"
            fav_bg = "#f39c12" if es_fav else "#7f8c8d"
            
            tk.Button(btn_frame, text=fav_text, bg=fav_bg, fg="white", font=("Arial", 10, "bold"), width=3,
                      command=lambda n=nombre: self.toggle_favorito(n)).pack(side="right", padx=2)

            col += 1
            if col > 2:  # Reorganiza en 3 columnas limpias
                col = 0
                row += 1

    def limpiar_pantalla(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = StremiLite(root)
    root.mainloop()
