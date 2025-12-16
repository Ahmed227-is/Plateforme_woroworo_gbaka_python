import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import home


class TransportOptimizerApp(tk.Tk):
    def __init__(self):
        super().__init__()  # Appelle le constructeur de la classe parent (Tk)

        # Paramètres de la fenêtre principale
        self.title("A PROPOS")
        self.geometry("1100x820")
        self.configure(bg="#000000")  # Fond sombre

        # Initialisation des composants
        self.setup_logo()
        self.setup_content_frame()
        self.setup_sections()
        self.setup_home_button()

    def setup_logo(self):
        """Charge et affiche le logo."""
        try:
            # Redimensionner et charger le logo
            logo_image = Image.open("logo1.png")
            logo_image = logo_image.resize((150, 120), Image.LANCZOS)
            logo_photo = ImageTk.PhotoImage(logo_image)

            # Ajout du logo
            self.logo_label = tk.Label(self, image=logo_photo, bg="#000000")
            self.logo_label.image = logo_photo  # Empêche la suppression par le garbage collector
            self.logo_label.place(x=10, y=10)

        except FileNotFoundError:
            # Logo par défaut en cas d'erreur
            self.logo_label = tk.Label(self, text="Logo", bg="#1A1A1A", fg="white", font=("Arial", 10, "bold"))
            self.logo_label.place(x=10, y=10)

    def setup_content_frame(self):
        """Crée et configure un frame central pour le contenu."""
        self.content_frame = tk.Frame(self, bg="#1A1A1A", bd=5, relief="ridge")
        self.content_frame.pack(pady=110, padx=200, fill="both", expand=True)

    def setup_sections(self):
        """Ajoute les différentes sections à l'interface."""
        # Section 1: BUT DE L'APPLICATION
        self.add_section(
            title="BUT DE L'APPLICATION",
            content="""Transport Optimizer a été conçu pour vous aider à planifier vos trajets efficacement et économiquement.
Grâce à cette application, vous pouvez trouver les meilleures options de transport en fonction de votre position et destination; 
consulter les gares disponibles, choisir l'itinéraire le plus pratique, et estimer le coût de votre voyage depuis le confort de votre domicile.""",
        )

        # Section 2: CONCEPTEURS
        self.add_section(
            title="CONCEPTEURS",
            content="""• ABDOULKARIMOU Abaradine Ahmed\n• ADOU Akissi Danielle Prunelle\n• ALEXANDRE M'Bo Erasthène\n• DIOMANDE Amy\n• M'bahigaou Josias""",
        )

        # Section 3: CONTACTS
        self.add_section(
            title="CONTACTS",
            content="""• Email: ahmedabdoulkarim682@gmail.com\n• Téléphone: +225 01 61 96 46 95""",
        )

    def add_section(self, title, content):
        """Ajoute une section avec un titre et un contenu."""
        # Titre de la section
        section_title = tk.Label(self.content_frame, text=title,
                                 bg="#1A1A1A", font=("mistral", 24, "bold"), fg="orange")
        section_title.pack(pady=10, anchor="center")

        # Contenu de la section
        section_content = tk.Label(self.content_frame, text=content,
                                   bg="#1A1A1A", font=("Times New Roman", 15),
                                   justify="left", wraplength=500, fg="white")
        section_content.pack(pady=10)
    
    def go_to_home(self):
        """Redirige l'utilisateur vers la page d'accueil."""
        self.destroy()
        app = home.TransportOptimizerHome()
        app.mainloop

    def setup_home_button(self):
        """Ajoute un bouton pour revenir à l'accueil."""
        home_button = tk.Button(self, text="Accueil", command=self.go_to_home,
                                bg="orange", fg="#1A1A1A", font=("mistral", 20, "bold"),
                                relief="flat", activebackground="lime",activeforeground="white",
                                bd=2, highlightthickness=5,width=10, height=1,)
        home_button.place(x=900, y=730)

    
        
      


# Lancement de l'application
if __name__ == "__main__":
    app = TransportOptimizerApp()
    app.mainloop()
