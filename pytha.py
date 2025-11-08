import customtkinter as ctk
import math

# Configuration de base pour CustomTkinter
ctk.set_appearance_mode("system")  # Modes: "System" (default), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (default), "dark-blue", "green"

# Fonction pour calculer la longueur manquante
def calculate():
    side_a = entry_a.get()
    side_b = entry_b.get()
    hypotenuse = entry_hyp.get()
    
    try:
        if hypotenuse:
            # Calcul d'un côté donné l'hypoténuse et l'autre côté
            hyp = float(hypotenuse)
            if side_a:
                a = float(side_a)
                result = math.sqrt(hyp**2 - a**2)
                result_label.configure(text=f"Longueur du côté b: {result:.2f}")
            elif side_b:
                b = float(side_b)
                result = math.sqrt(hyp**2 - b**2)
                result_label.configure(text=f"Longueur du côté a: {result:.2f}")
        else:
            # Calcul de l'hypoténuse
            a = float(side_a)
            b = float(side_b)
            result = math.sqrt(a**2 + b**2)
            result_label.configure(text=f"Hypoténuse: {result:.2f}")
    except ValueError:
        result_label.configure(text="Entrée invalide, veuillez entrer des nombres.")

# Création de la fenêtre principale
app = ctk.CTk()
app.title("Calculateur de triangle")
largeur = 400
hauteur = 400
largeurEcran = app.winfo_screenwidth()
hauteurEcran = app.winfo_screenheight()
x = (largeurEcran/2) - (largeur/2)
y = (hauteurEcran/2) - (hauteur/2)
app.geometry("%dx%d+%d+%d" % (largeur, hauteur, x, y ))

# Création des entrées et des étiquettes
label_a = ctk.CTkLabel(app, text="Longueur du côté a:")
label_a.pack(pady=10)
entry_a = ctk.CTkEntry(app)
entry_a.pack()

label_b = ctk.CTkLabel(app, text="Longueur du côté b:")
label_b.pack(pady=10)
entry_b = ctk.CTkEntry(app)
entry_b.pack()

label_hyp = ctk.CTkLabel(app, text="Longueur de l'hypoténuse:")
label_hyp.pack(pady=10)
entry_hyp = ctk.CTkEntry(app)
entry_hyp.pack()

# Bouton pour effectuer le calcul
calculate_button = ctk.CTkButton(app, text="Calculer", command=calculate)
calculate_button.pack(pady=20)

# Étiquette pour afficher le résultat
result_label = ctk.CTkLabel(app, text="", font=("Arial",20,"bold"), text_color="red" )
result_label.pack(pady=10)


# Boucle principale de l'application
app.mainloop()

