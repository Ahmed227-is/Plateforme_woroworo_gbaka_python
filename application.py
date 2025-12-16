from tkinter import Tk, Label, Button, Entry, messagebox, Frame
import pandas as pd
import requests
import folium
import webbrowser
from geopy.distance import geodesic
from geopy.geocoders import Nominatim
from PIL import Image, ImageTk
import home



class TransportOptimizer:
    CSV_GARES = "gares.csv"
    PRICE_PER_KM = 100  # Prix dynamique : 100 FCFA par km

    def __init__(self):
        self.load_data()

    
    # Charger les données
    def load_data(self):
        """Charge les fichiers des gares."""
        try:
            self.gares = pd.read_csv(self.CSV_GARES)
        except FileNotFoundError:
            messagebox.showerror("Erreur", "Le fichier des gares est manquant.")
            exit()

    
    # Géolocalisation
    def get_coordinates(self, location_query):
        """Retourne les coordonnées GPS d'une adresse."""
        try:
            geolocator = Nominatim(user_agent="transport_optimizer")
            location = geolocator.geocode(location_query)
            if location:
                return location.latitude, location.longitude
            else:
                messagebox.showerror("Erreur", "Localisation non trouvée.")
                return None, None
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur géolocalisation : {e}")
            return None, None

    # ============================
    # Recherche de la gare la plus proche
    # ============================
    def find_nearest_station(self, user_lat, user_lon):
        """Trouve la gare la plus proche."""
        self.gares['distance_user'] = self.gares.apply(
            lambda row: geodesic((user_lat, user_lon), (row['latitude'], row['longitude'])).kilometers, axis=1
        )
        # Retourne la gare la plus proche
        nearest_station = self.gares.loc[self.gares['distance_user'].idxmin()]
        return nearest_station

    # ============================
    # Itinéraire réaliste avec OSRM
    # ============================
    def get_route(self, start_lat, start_lon, end_lat, end_lon):
        """Récupère l'itinéraire réaliste avec OSRM."""
        url = f"http://router.project-osrm.org/route/v1/driving/{start_lon},{start_lat};{end_lon},{end_lat}?overview=full&geometries=geojson"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()["routes"][0]["geometry"]
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur API itinéraire : {e}")
            return None

    # ============================
    # Calcul du prix dynamique
    # ============================
    def calculate_dynamic_price(self, start_lat, start_lon, end_lat, end_lon):
        """Calcule le prix approximatif (100 FCFA/km, arrondi au multiple de 50 inférieur)."""
        distance = geodesic((start_lat, start_lon), (end_lat, end_lon)).kilometers
        price = int(distance * self.PRICE_PER_KM)
        return (price // 50) * 50  # Arrondi au multiple de 50 inférieur

    # ============================
    # Générer la carte
    # ============================
    def create_map(self, user_lat, user_lon, station, dest_lat, dest_lon,destination):
        """Génère la carte avec l'itinéraire sélectionné."""
        try:
            user_map = folium.Map(location=[user_lat, user_lon], zoom_start=15)

            # Marqueur pour la position actuelle
            folium.Marker(
                [user_lat, user_lon],
                tooltip="<b>Ma position</b>",
                popup="Ma position",
                icon=folium.Icon(color="blue", icon="glyphicon glyphicon-user")
            ).add_to(user_map)

            # Ajouter toutes les gares
            for _, row in self.gares.iterrows():
                folium.Marker(
                    [row['latitude'], row['longitude']],
                    tooltip=f"<b>{row['nom']}</b>",
                    popup=f"{row['nom']}",
                    icon=folium.Icon(color="orange", icon="taxi", prefix = 'fa')
                ).add_to(user_map)

            # Tracer l'itinéraire
            total_price = 0

            # Segment 1 : Position -> Gare la plus proche (bleu)
            route1 = self.get_route(user_lat, user_lon, station['latitude'], station['longitude'])
            if route1:
                folium.GeoJson(route1, style_function=lambda x: {'color': 'blue', 'weight': 6}).add_to(user_map)

            # Segment 2 : Gare -> Destination (vert)
            route2 = self.get_route(station['latitude'], station['longitude'], dest_lat, dest_lon)
            price = self.calculate_dynamic_price(station['latitude'], station['longitude'], dest_lat, dest_lon)
            total_price += price
            if route2:
                folium.GeoJson(route2, style_function=lambda x: {'color': 'green', 'weight': 6}).add_to(user_map)

            # Affichage du prix total
            folium.Marker(
                [dest_lat, dest_lon],
                tooltip=f"<b>Le prix du transport total pour la destination {destination} est de {total_price} FCFA</b>",
                popup=f"Prix Total : {total_price} FCFA",
                icon=folium.Icon(color="red", icon="glyphicon glyphicon-usd")
            ).add_to(user_map)

            user_map.save("itineraire.html")
            webbrowser.open("itineraire.html")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur carte : {e}")

    # ============================
    # Interface utilisateur
    # ============================
    def launch_interface(self):
        # ============================
        # Fenêtre principale
        # ============================
        root = Tk()
        root.title("Transport Optimizer")
        root.geometry("1100x820")
        root.configure(bg="#000000")  # Fond noir

        # ============================
        # Ajouter le logo
        # ============================
        try:
            # Charger et redimensionner le logo
            logo_image = Image.open("logo1.png")
            logo_image = logo_image.resize((150, 120), Image.LANCZOS)
            logo_photo = ImageTk.PhotoImage(logo_image)

            # Afficher le logo
            logo_label = Label(root, image=logo_photo, bg="#000000")
            logo_label.image = logo_photo  # Pour éviter la suppression par le garbage collector
            logo_label.place(x=20, y=20)  # Positionner en haut à gauche

        except FileNotFoundError:
            # Si le logo est introuvable, afficher un texte à la place
            Label(root, text="Logo", bg="#000000", fg="white", font=("Arial", 10, "bold")).place(x=20, y=20)

        # ============================
        # Titre principal
        # ============================
        Label(
            root,
            text="OPTIMISEUR DE TRANSPORT",
            font=("Mistral", 35, "bold"),
            bg='#000000',
            fg='orange'
        ).place(relx=0.5, rely=0.1, anchor='center')  # Centré en haut

        # ============================
        # Contenu central (Frame)
        # ============================
        content_frame = Frame(root, bg="#1A1A1A", bd=5, relief="ridge")  # Bordure avec effet
        content_frame.place(relx=0.5, rely=0.5, anchor="center", width=700, height=400)

        # ============================
        # Champs de saisie (position et destination)
        # ============================
        Label(
            content_frame,
            text="Votre position :",
            font=("Verdana", 14),
            bg="#1A1A1A",
            fg="white"
        ).pack(pady=10)

        location_entry = Entry(content_frame, font=("Verdana", 14), width=40, bd=2, relief="groove")
        location_entry.pack(pady=10)

        Label(
            content_frame,
            text="Destination :",
            font=("Verdana", 14),
            bg="#1A1A1A",
            fg="white"
        ).pack(pady=10)

        destination_entry = Entry(content_frame, font=("Verdana", 14), width=40, bd=2, relief="groove")
        destination_entry.pack(pady=10)

        # ============================
        # Bouton pour lancer l'itinéraire
        # ============================
        def on_find_station():
            # Récupérer les informations entrées
            user_lat, user_lon = self.get_coordinates(location_entry.get())
            dest_lat, dest_lon = self.get_coordinates(destination_entry.get())
            nearest = self.find_nearest_station(user_lat, user_lon)  # Trouver la gare la plus proche
            destination = destination_entry.get().capitalize()  # Mettre en majuscule la première lettre
            self.create_map(user_lat, user_lon, nearest, dest_lat, dest_lon, destination)

        Button(
            content_frame,
            text="Trouver Itinéraire",
            command=on_find_station,
            font=("Mistral", 24, "bold"),
            bg='orange',
            fg="#1A1A1A",
            relief="flat",
            activebackground="lime",
            activeforeground="white",
            padx=20,
            pady=10
        ).pack(pady=20)

        # rediction vers la page d'accueil
        def go_to_home():
            """Redirige l'utilisateur vers la page d'accueil."""
            root.destroy()
            app = home.TransportOptimizerHome()
            app.mainloop

    
        home_button =Button(text="Accueil",
                                bg="orange", fg="#1A1A1A",command=go_to_home, font=("mistral", 24, "bold"),
                                relief="flat", activebackground="lime",
                                bd=2, highlightthickness=5,width=10, height=1,activeforeground="white")
        home_button.place(x=900, y=730)

        # ============================
        # Lancer la fenêtre
        # ============================
        root.mainloop()
        
        


if __name__ == "__main__":
    app = TransportOptimizer()
    app.launch_interface()
