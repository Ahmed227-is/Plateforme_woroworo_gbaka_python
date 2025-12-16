import tkinter as tk
from PIL import Image, ImageTk  # Import de Pillow

def creer_page_accueil():
    # Création de la fenêtre principale
    root = tk.Tk()
    root.title("Page d'accueil")
    root.geometry("1000x600")  # Dimensions initiales, ajustable à l'écran
    root.configure(bg="#FFA500")  # Couleur de fond jaune orangé
    root.resizable(True, True)  # Permet à la fenêtre de redimensionner

    # Chargement du logo avec Pillow
    logo_image = Image.open(r"c:\Users\HP\Documents\PROJET_ADOU\lg.jpg")  # Remplace par le chemin de ton logo
    logo = ImageTk.PhotoImage(logo_image)  # Conversion pour Tkinter
    logo_label = tk.Label(root, image=logo, bg="#FFA500")
    logo_label.place(x=10, y=10)  # Position à ajuster selon la taille du logo

    # Texte de bienvenue centré en haut
    bienvenue = tk.Label(root, text="Bienvenue sur l'application", font=("Helvetica", 24), bg="#FFA500", fg="black")
    bienvenue.place(relx=0.5, rely=0.1, anchor="center")

    # Texte descriptif centré au milieu
    description = tk.Label(root, text="Ceci est la description de l'application.", font=("Helvetica", 16), bg="#FFA500", fg="black", wraplength=800)
    description.place(relx=0.5, rely=0.4, anchor="center")

    # Création des boutons avec des images
    img_connexion = Image.open(r"c:\Users\HP\Documents\PROJET_ADOU\connection.jpg")  # Remplace par ton image
    img_connexion = ImageTk.PhotoImage(img_connexion)
    btn_connexion = tk.Button(root, image=img_connexion, bg="#FFA500", relief="flat", command=lambda: print("Connexion"))
    btn_connexion.place(relx=0.3, rely=0.6, anchor="center")

    img_creer_compte = Image.open(r"c:\Users\HP\Documents\PROJET_ADOU\inscrire.jpg")  # Remplace par ton image
    img_creer_compte = ImageTk.PhotoImage(img_creer_compte)
    btn_creer_compte = tk.Button(root, image=img_creer_compte, bg="#FFA500", relief="flat", command=lambda: print("Créer un compte"))
    btn_creer_compte.place(relx=0.7, rely=0.6, anchor="center")

    # Boutons "Info" et "À propos" en bas à droite
    img_info = Image.open(r"c:\Users\HP\Documents\PROJET_ADOU\info.jpg")  # Remplace par ton image
    img_info = ImageTk.PhotoImage(img_info)
    btn_info = tk.Button(root, image=img_info, bg="#FFA500", relief="flat", command=lambda: print("Info"))
    btn_info.place(relx=1.0, rely=0.95, anchor="se", x=-10, y=-10)  # Positionnement ajusté

    img_apropos = Image.open(r"c:\Users\HP\Documents\PROJET_ADOU\apropos.jpg")  # Remplace par ton image
    img_apropos = ImageTk.PhotoImage(img_apropos)
    btn_apropos = tk.Button(root, image=img_apropos, bg="#FFA500", relief="flat", command=lambda: print("À propos"))
    btn_apropos.place(relx=0.9, rely=0.95, anchor="se", x=-10, y=-10)  # Positionnement ajusté

    # Affichage de la fenêtre
    root.mainloop()

# Appel de la fonction pour créer la page d'accueil
creer_page_accueil()


