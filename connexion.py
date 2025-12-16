import customtkinter as ctk
from tkinter import messagebox
import pandas as pd
from PIL import Image
import os
import application


class TransportOptimizerConnect:
    CSV_FILE = "users.csv"

    def __init__(self):
        # Configuration globale
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

    # ============================
    # Vérification des identifiants
    # ============================
    def verifier_identifiants(self, username, password):
        if not os.path.exists(self.CSV_FILE):
            return False, "Aucun compte n'existe encore. Veuillez en créer un."

        try:
            users = pd.read_csv(self.CSV_FILE)
            users['identifiant'] = users['identifiant'].astype(str).str.strip()
            users['mot_de_passe'] = users['mot_de_passe'].astype(str).str.strip()

            user = users[
                (users['identifiant'] == username.strip()) &
                (users['mot_de_passe'] == password.strip())
            ]

            if not user.empty:
                return True, "Connexion réussie !"
            elif username in users['identifiant'].values:
                return False, "Mot de passe incorrect."
            else:
                return False, "Aucun compte trouvé avec cet identifiant."
        except Exception as e:
            return False, f"Erreur : {e}"

    # ============================
    # Création de compte
    # ============================
    def creer_compte(self, nom, prenom, identifiant, nationalite, mot_de_passe, profession, quartier):
        user_data = {
            "nom": nom,
            "prenom": prenom,
            "nationalite": nationalite,
            "identifiant": identifiant,
            "mot_de_passe": mot_de_passe,
            "profession": profession,
            "quartier": quartier
        }

        if os.path.exists(self.CSV_FILE):
            users = pd.read_csv(self.CSV_FILE)
            if identifiant in users['identifiant'].values:
                return False, "Cet identifiant est déjà utilisé."

            new_user = pd.DataFrame([user_data])
            new_user.to_csv(self.CSV_FILE, mode='a', header=False, index=False)
        else:
            new_user = pd.DataFrame([user_data])
            new_user.to_csv(self.CSV_FILE, index=False)

        return True, "Compte créé avec succès."

    # ============================
    # Interface Connexion
    # ============================
    def connexion_interface(self):
        login = ctk.CTk()
        login.geometry("600x400")
        login.title("Connexion")

        # Logo
        try:
            logo_image = ctk.CTkImage(light_image=Image.open("logo1.png"),
                                      dark_image=Image.open("logo1.png"), size=(80, 70))
            self.logo_image = logo_image  # Stocker l'image
            logo_label = ctk.CTkLabel(master=login, image=self.logo_image, text="")
            logo_label.place(x=10, y=10)
        except FileNotFoundError:
            logo_label = ctk.CTkLabel(master=login, text="Logo introuvable", font=("Arial", 10, "bold"))
            logo_label.place(x=10, y=10)

        # Frame principal
        frame = ctk.CTkFrame(master=login)
        frame.pack(pady=20, padx=130, fill="both", expand=True)

        ctk.CTkLabel(master=frame, text="Se connecter", font=("Arial", 24)).pack(pady=12, padx=10)

        champ1 = ctk.CTkEntry(master=frame, placeholder_text="Identifiant")
        champ1.pack(pady=12)

        champ2 = ctk.CTkEntry(master=frame, placeholder_text="Mot de passe", show="*")
        champ2.pack(pady=12)

        def connexion_action():
            username = champ1.get()
            password = champ2.get()
            success, message = self.verifier_identifiants(username, password)
            if success:
                login.destroy()
                app = application.TransportOptimizer()
                app.launch_interface()
            else:
                messagebox.showerror("Erreur", message)

        ctk.CTkButton(master=frame, text="Connexion", command=connexion_action).pack(pady=12, padx=10)
        

        login.mainloop()

    # ============================
    # Interface création de compte
    # ============================
    def ouvrir_creation_compte(self):
        create_account_window = ctk.CTk()
        create_account_window.geometry("800x700")
        create_account_window.title("Création de compte")

        frame = ctk.CTkFrame(create_account_window, corner_radius=10)
        frame.pack(pady=20, padx=130, fill="both", expand=True)

        ctk.CTkLabel(frame, text="Créer un compte", font=("Arial", 20)).pack(pady=10)

        entries = {}
        labels = ["Nom", "Prénom", "Nationalité", "Identifiant", "Mot de passe", "Profession", "Quartier"]
        for label in labels:
            ctk.CTkLabel(frame, text=label, font=("Verdana", 14)).pack(pady=5)
            entry = ctk.CTkEntry(frame, placeholder_text=label, font=("Verdana", 12))
            entry.pack(pady=5)
            entries[label] = entry

        def creer_compte_action():
            values = {label: entries[label].get() for label in labels}
            if all(values.values()):
                success, message = self.creer_compte(
                    values["Nom"], values["Prénom"], values["Identifiant"], values["Nationalité"],
                    values["Mot de passe"], values["Profession"], values["Quartier"]
                )
                if success:
                    messagebox.showinfo("Succès", message)
                    create_account_window.destroy()
                    self.connexion_interface()
                else:
                    messagebox.showerror("Erreur", message)
            else:
                messagebox.showwarning("Attention", "Veuillez remplir tous les champs.")

        ctk.CTkButton(frame, text="Créer", command=creer_compte_action).pack(pady=20)
        create_account_window.mainloop()

# ============================
# Lancement de l'application
# ============================
if __name__ == "__main__":
    app = TransportOptimizerConnect()
    app.connexion_interface()
