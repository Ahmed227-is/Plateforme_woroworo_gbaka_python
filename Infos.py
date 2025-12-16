import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import home


class TransportOptimizerInfo(tk.Tk):
    def __init__(self):
        super().__init__()  # Appel au constructeur parent (Tk)

        # Paramètres de la fenêtre principale
        self.title("Informations")
        self.geometry("1100x820")
        self.configure(bg="#000000")  # Fond sombre

        # Initialisation des composants
        self.setup_logo()
        self.setup_content_frame()
        self.setup_info_section()
        self.setup_home_button()

    # ==========================
    # Chargement du logo
    # ==========================
    def setup_logo(self):
        """Charge et affiche le logo."""
        try:
            # Redimensionner et charger le logo
            logo_image = Image.open("logo1.png")
            logo_image = logo_image.resize((150, 120), Image.LANCZOS)
            logo_photo = ImageTk.PhotoImage(logo_image)

            # Ajouter le logo dans la fenêtre
            self.logo_label = tk.Label(self, image=logo_photo, bg="#000000")
            self.logo_label.image = logo_photo  # Pour éviter que l'image soit supprimée par le garbage collector
            self.logo_label.place(x=10, y=10)

        except FileNotFoundError:
            # Affiche un texte par défaut si le fichier image est introuvable
            self.logo_label = tk.Label(self, text="Logo", bg="#1A1A1A", fg="white", font=("Arial", 10, "bold"))
            self.logo_label.place(x=10, y=10)

    # ==========================
    # Création du Frame
    # ==========================
    def setup_content_frame(self):
        """Crée un frame pour organiser les informations."""
        self.content_frame = tk.Frame(self, bg="#1A1A1A", bd=5, relief="ridge")
        self.content_frame.pack(pady=110, padx=200, fill="both", expand=True)

    # ==========================
    # Section d'informations
    # ==========================
    def setup_info_section(self):
        """Ajoute la section des informations dans le Frame."""
        # Titre de la section
        title_label = tk.Label(self.content_frame, text="INFORMATIONS",
                               bg="#1A1A1A", font=("mistral", 24, "bold"), fg="orange")
        title_label.pack(pady=10, anchor="center")

        # Texte explicatif avec emojis et instructions
        info_text = (
            "🚗 Bienvenue sur Transport Optimizer ! 🎉\n\n"
            "Vous êtes prêt à optimiser vos trajets ? Voici ce que vous pouvez faire avec notre application magique :\n\n"
            "- Créez un compte ou connectez-vous facilement pour accéder à tous nos services ! 😃\n"
            "- Indiquez votre position et destination à **Cocody** pour commencer. 📍\n"
            "- Voir toutes les gares de taxis \"warrens\" sur votre trajet et choisissez la meilleure option ! 🏙️\n"
            "- Choisissez l'itinéraire parfait :\n\n"
            "   • La gare la plus proche de vous 🏃‍♀️\n"
            "   • La gare la moins chère 💰\n\n"
            "- Visualisez votre trajet avec une carte détaillée des gares disponibles à **Cocody**. 🗺️\n"
            "- Consultez le prix de chaque segment et le coût total avant même de partir. 💵\n\n"
            "Notre mission : **simplifier vos trajets** tout en vous permettant de **faire des économies !** 🚀"
        )

        # Affichage du texte explicatif
        info_label = tk.Label(self.content_frame, text=info_text,
                              bg="#1A1A1A", font=("Times New Roman", 15),
                              justify="left", wraplength=500, fg="white")
        info_label.pack(pady=10)

    # ==========================
    # Bouton "Accueil"
    # ==========================
    def setup_home_button(self):
        """Ajoute un bouton pour revenir à l'accueil."""
        home_button = tk.Button(self, text="Accueil", command=self.go_to_home,
                                bg="orange", fg="#1A1A1A", font=("mistral", 20, "bold"),
                                relief="flat", activebackground="lime",
                                activeforeground="white", bd=2, highlightthickness=5, width=10, height=1,)
        home_button.place(x=900, y=730)  # Positionnement

    def go_to_home(self):
        self.destroy()
        app = home.TransportOptimizerHome()
        app.mainloop


# ==========================
# Lancement de l'application
# ==========================
if __name__ == "__main__":
    app = TransportOptimizerInfo()
    app.mainloop()
