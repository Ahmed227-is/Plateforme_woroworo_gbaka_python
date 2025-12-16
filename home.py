import tkinter as tk
from PIL import Image, ImageTk
import apropos
import Infos
import connexion


class TransportOptimizerHome(tk.Tk):
    def __init__(self):
        super().__init__()

        # ============================
        # Configuration générale de la fenêtre
        # ============================
        self.title("Page d'accueil")
        self.geometry("1100x810")

        # Ajouter un fond d'écran
        self.setup_background()

        # Charger le logo et configurer l'interface
        self.setup_logo()
        self.setup_texts()
        self.setup_buttons()

        # Initialisation des variables d'animation
        self.label1_x = -500  # Position initiale hors écran pour le premier label
        self.label2_x = -500  # Position initiale hors écran pour le deuxième label

        # Lancer les animations
        self.animate_label1()
        self.animate_label2()

    # ============================
    # Ajouter un fond d'écran
    # ============================
    def setup_background(self):
        """Configure une image en arrière-plan."""
        try:
            # Charger et redimensionner l'image de fond
            bg_image = Image.open("t.jpg")
            bg_image = bg_image.resize((1100, 810))  # Ajuster à la taille de la fenêtre
            self.bg = ImageTk.PhotoImage(bg_image)

            # Créer un label pour l'image
            bg_label = tk.Label(self, image=self.bg)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)  # Occuper toute la fenêtre
        except FileNotFoundError:
            print("Image de fond non trouvée.")

    # ============================
    # Ajouter le logo
    # ============================
    def setup_logo(self):
        """Charge et affiche le logo."""
        try:
            image = Image.open(r"PROJET_ADOU\PROJET_ADOU\lg.jpg")
            image = image.resize((150, 120))
            self.logo = ImageTk.PhotoImage(image)
            logo_label = tk.Label(self, image=self.logo, bg="#000000")
            logo_label.place(x=10, y=10)
        except FileNotFoundError:
            tk.Label(self, text="Logo", font=("Arial", 20), fg="white").place(x=10, y=10)

    # ============================
    # Ajouter les textes
    # ============================
    def setup_texts(self):
        """Affiche les textes de bienvenue et description."""
        tk.Label(self, text="BIENVENUE SUR TRANSPORT OPTIMIZER !", font=("mistral", 35, "bold"),
                 bg='#000000', fg='orange').place(relx=0.55, rely=0.1, anchor='center')

        self.description_text1 = tk.Label(self, text="TRANSPORT OPTIMIZER vous facilite le déplacement dans la commune de COCODY",
                                          font=("Imprint MT Shadow", 14), bg='#000000', fg='white', wraplength=800)
        self.description_text1.place(x=-500, y=300)

        self.description_text2 = tk.Label(self, text="Laissez-lui vous proposer la meilleure course selon votre position",
                                          font=("Imprint MT Shadow", 14), bg='#000000', fg='white', wraplength=800)
        self.description_text2.place(x=-500, y=350)

    # ============================
    # Ajouter les boutons
    # ============================
    def setup_buttons(self):
        """Crée les boutons de navigation."""
        button_frame = tk.Frame(self, bg='#000000')
        button_frame.place(relx=0.5, rely=0.55, anchor='center')

        tk.Button(button_frame, text="Se connecter", command=self.go_to_connexion, width=10, height=1,
                  bg="orange", fg="#1A1A1A", font=("mistral", 20, "bold"), relief="flat", bd=2, padx=15,
                  activebackground="lime", activeforeground="white").pack(side="left", padx=10)

        tk.Button(button_frame, text="Créer un compte", command=self.go_to_creation_compte, width=10, height=1,
                  bg="orange", fg="#1A1A1A", font=("mistral", 20, "bold"), relief="flat", bd=2, padx=15,
                  activebackground="lime", activeforeground="white").pack(side="right", padx=10)

        tk.Button(self, text="Infos", command=self.go_to_info, bg="orange", fg="#1A1A1A",
                  font=("mistral", 20, "bold"), width=10, height=1, relief="flat", bd=2,
                  activebackground="lime", activeforeground="white").place(relx=0.9, rely=0.80, anchor='ne')

        tk.Button(self, text="À propos", command=self.go_to_apropos, bg="orange", fg="#1A1A1A",
                  font=("mistral", 20, "bold"), width=10, height=1, relief="flat", bd=2,
                  activebackground="lime", activeforeground="white").place(relx=0.7, rely=0.80, anchor='ne')

    # ============================
    # Navigation
    # ============================
    def go_to_apropos(self):
        self.destroy()
        app = apropos.TransportOptimizerApp()
        app.mainloop()

    def go_to_info(self):
        self.destroy()
        app = Infos.TransportOptimizerInfo()
        app.mainloop()

    def go_to_connexion(self):
        self.destroy()
        app = connexion.TransportOptimizerConnect()
        app.connexion_interface()

    def go_to_creation_compte(self):
        self.destroy()
        app = connexion.TransportOptimizerConnect()
        app.ouvrir_creation_compte()

    # ============================
    # Animation des textes
    # ============================
    def animate_label1(self):
        if self.label1_x < 400:
            self.label1_x += 2
        else:
            self.label1_x = -500

        self.description_text1.place(x=self.label1_x, y=300)
        self.after(20, self.animate_label1)

    def animate_label2(self):
        if self.label2_x < 400:
            self.label2_x += 2
        else:
            self.label2_x = -500

        self.description_text2.place(x=self.label2_x, y=350)
        self.after(20, self.animate_label2)


# ============================
# Lancement de l'application
# ============================
if __name__ == "__main__":
    app = TransportOptimizerHome()
    app.mainloop()
