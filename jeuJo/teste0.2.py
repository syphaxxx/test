from _typeshed import Self
import random

class Ennemi:
    def __init__(self, nom, points_de_vie_max, force, degats, experience):
        self.nom = nom
        self.points_de_vie_max = 100  # Points de vie maximum par défaut
        self.points_de_vie = points_de_vie_max  # Initialise les points de vie avec la valeur fournie
        self.force = force
        self.degats = degats
        self.experience = experience


    def point_de_vie(self):
            """Renvoie le nombre de points de vie actuels de l'ennemi."""
            return self.points_de_vie


    def     points_de_vie_max(self):
            """Renvoie le nombre maximum de points de vie de l'ennemi."""
            return self.points_de_vie_max


    def est_vivant(self):
        return self.points_de_vie > 0



    def recevoir_degats(self, quantite):
        self.points_de_vie -= quantite
        if self.points_de_vie <= 0:
            print(f"{self.nom} est vaincu.")
            return True
        return False
    


    def attaquer(self, personnage):
        """Inflige des dégâts au personnage."""
        if not personnage.est_vivant():
            print(f"{personnage.nom} est déjà vaincu.")
            return

        degats_infliges = self.calculer_degats()
        personnage.recevoir_degats(degats_infliges)
        personnage.points_de_vie -= self.degats
        print(f"{self.nom} attaque {personnage.nom} et lui inflige {self.degats} points de vie de dégâts.")



    def calculer_degats(self):
        """Calcule les dégâts infligés par l'ennemi."""
        # Vous pouvez ajuster cette formule selon les règles de votre jeu
        return self.degats + (self.force // 2)



    def donner_experience(self):
        """Retourne l'expérience gagnée lorsque l'ennemi est vaincu."""
        if self.points_de_vie <= 0:  # L'ennemi est vaincu
            return self.experience
        return 0  # Aucune expérience si l'ennemi n'est pas vaincu



    def generer_ennemis(self):
        """Génère des ennemis pour une salle."""
        ennemis = []
        roll = random.randint(1, 10)
        if roll == 1:
            return ennemis  # Pas d'ennemis
        elif 2 <= roll <= 3:
            nombre_ennemis = 1
        elif 4 <= roll <= 5:
            nombre_ennemis = 2
        elif 6 <= roll <= 7:
            nombre_ennemis = 3
        elif 8 <= roll <= 9:
            nombre_ennemis = 4
        else:
            nombre_ennemis = 1  # Un boss, à implémenter

        for _ in range(nombre_ennemis):
            ennemi = self.creer_ennemi()
            ennemis.append(ennemi)

        return ennemis



    def creer_ennemi(self):
        """Crée un ennemi unique."""
        type_ennemi = random.choice([Squelette, Gobelin])
        if type_ennemi == Squelette:
            return Squelette(f"Squelette {random.randint(1, 100)}")  # Numéro aléatoire pour diversité
        else:
            return Gobelin(f"Gobelin {random.randint(1, 100)}")



class Squelette(Ennemi):
    def __init__(self, nom):
        super().__init__(nom, 20, 5, 1, 15)



class Gobelin(Ennemi):
    def __init__(self, nom):
        super().__init__(nom, 15, 4, 1, 10)





class Personnage:
    def __init__(self, nom, points_de_vie_max=100, force=10, rapidite=10, degats_base=5):
        self.nom = nom
        self.points_de_vie_max = points_de_vie_max
        self.points_de_vie = self.points_de_vie_max
        self.force = force
        self.rapidite = rapidite
        self.degats_base = degats_base
        self.niveau = 1
        self.experience = 0
        self.points_a_distribuer = 0
        self.points_d_action_max = 3
        self.points_d_action = self.points_d_action_max
        self.peut_recuperer_points_d_action = True
        self.points_action_recuperes_ce_tour = 0
        self.inventaire = []



    def point_de_vie(self):
            """Renvoie le nombre de points de vie actuels du personnage."""
            return self.points_de_vie


    def     point_de_vie_max(self):
            """Renvoie le nombre maximum de points de vie du personnage."""
            return self.points_de_vie_max


    def restaurer_points_d_action(self):
        """Restaure les points d'action du personnage à la fin de son tour (lorsqu'il passe son tour)."""
        if not self.points_action_recuperes_ce_tour:  # Vérifie si les points n'ont pas déjà été récupérés ce tour
            if self.points_d_action < self.points_d_action_max:
                self.points_d_action = min(self.points_d_action + 3, self.points_d_action_max)
                print(f"{self.nom} a maintenant {self.points_d_action} points d'action.")
            else:
                print(f"{self.nom} a déjà le maximum de points d'action ({self.points_d_action_max}).")
            self.points_action_recuperes_ce_tour = True  # Marque les points comme récupérés ce tour

    def point_action_recuperes_ce_tour(self):
        """Réinitialise la possibilité de récupérer des points d'action ce tour."""
        self.points_action_recuperes_ce_tour = False

    def points_action_recuperes_ce_tour(self):
        """Vérifie si le personnage a déjà récupéré des points d'action ce tour."""
        return self.points_action_recuperes_ce_tour

    def reset_points_action_recuperes_ce_tour(self):
        """Réinitialise la variable de contrôle des points d'action récupérés ce tour."""
        self.points_action_recuperes_ce_tour = False


    def points_d_action_suffisants(self, cout_action):
        """Vérifie si le personnage a suffisamment de points d'action pour une action donnée."""
        return self.points_d_action >= cout_action

    def consommer_points_d_action(self, cout_action):
        """Consomme des points d'action pour une action donnée."""
        if self.points_d_action_suffisants(cout_action):
            self.points_d_action -= cout_action
            return True
        else:
            print("Points d'action insuffisants. L'action est annulée.")
            return False



    def est_vivant(self):
        if self.points_de_vie > 0:
            return True
        else:
            return False



    def verifier_montee_niveau(self):
        seuil_niveau = 10 * self.niveau
        if self.experience >= seuil_niveau:  # Correction : utilisation de self.experience
            self.niveau += 1
            self.points_a_distribuer += 3
            print(f"Félicitations ! Vous êtes passé au niveau {self.niveau}. Vous avez {self.points_a_distribuer} points à distribuer.")
            # self.distribuer_points()  # Supposant que cette méthode existe



    def recevoir_degats(self, quantite):
        self.points_de_vie -= quantite
        if self.points_de_vie <= 0:
            print(f"{self.nom} est vaincu.")
            return True
        return False



    def calculer_degats(self, type_attaque):
        """Calcule les dégâts en fonction du type d'attaque."""
        if type_attaque == "legere":
            return self.degats_base + self.force + sum(random.randint(1, 3) for _ in range(2))
        elif type_attaque == "lourde":
            return self.degats_base + self.force * 2 + random.randint(1, 10)
        return 0



    def attaquer(self, cible, type_attaque="legere"):
        """Effectue une attaque légère ou lourde en fonction du type spécifié."""
        cout_action = {"legere": 1, "lourde": 2}.get(type_attaque, 0)

        if not cible or not isinstance(cible, Ennemi) or not cible.est_vivant():
            print("Cible non valide ou déjà vaincue.")
            return False

        if self.points_d_action < cout_action:
            print(f"Pas assez de points d'action pour une attaque {type_attaque}.")
            return False

        degats = self.calculer_degats(type_attaque)
        self.points_d_action -= cout_action
        cible.recevoir_degats(degats)
        print(f"{self.nom} réalise une attaque {type_attaque} sur {cible.nom}, infligeant {degats} points de vie de dégâts.")
        return True



    def choisir_cible(self, ennemis):
            print("Choisissez une cible :")
            for i, ennemi in enumerate(ennemis):
                if ennemi.est_vivant():
                    print(f"{i + 1}. {ennemi.nom}")

            while True:
                choix = input("Entrez le numéro de l'ennemi à attaquer: ")
                if choix.isdigit() and 1 <= int(choix) <= len(ennemis) and ennemis[int(choix) - 1].est_vivant():
                    return ennemis[int(choix) - 1]
                else:
                    print("Choix invalide. Veuillez choisir un ennemi valide.")



    def choix_action(self):
        if self.points_d_action <= 0:
            print("Vous n'avez plus de points d'action et devez passer votre tour.")
            return "passer"
        
        action_map = {"1": "attaque_legere", "2": "attaque_lourde", "3": "utiliser_objet", "4": "passer"}
        action = action_map.get(choix, None)

        if action and self.points_d_action >= {"attaque_legere": 1, "attaque_lourde": 2}.get(action, 0):
            return action

        print("Choix invalide ou points d'action insuffisants.")
        return "passer"

    





class Combat:
    def __init__(self, personnage, ennemis):
        self.personnage = personnage
        self.ennemis = ennemis



    def afficher_points_de_vie(self):
        """Affiche les points de vie du personnage et des ennemis."""
        print(f"\n{self.personnage.nom} a {self.personnage.points_de_vie} points de vie.")
        for i, ennemi in enumerate(self.ennemis, start=1):
            print(f"Ennemi {i} ({ennemi.nom}) a {ennemi.points_de_vie} points de vie.")



    def tour_de_combat(self, ennemis):
        joueur_commence = random.randint(1, 5) <= 4  # Le joueur a 4 chances sur 5 de commencer en premier
        tour = 1  # Compteur de tour initialisé à 1

        while self.personnage.est_vivant() and any(e.est_vivant() for e in ennemis):
            if joueur_commence:
                # Tour du joueur
                print(f"\n--- Tour {tour} - Tour du Joueur ---")
                choix_action = self.personnage.choix_action()
                if choix_action in ["attaque_lourde", "attaque_legere"]:
                    cible = self.personnage.choisir_cible(ennemis)
                    if cible:
                        self.personnage.attaquer(cible, type_attaque=choix_action)
                elif choix_action == "passer":
                    print(f"{self.personnage.nom} passe son tour.")
                    joueur_commence = False  # Passer le tour au tour des ennemis

                self.afficher_points_de_vie()

                if not self.personnage.est_vivant():
                    print("Vous avez été vaincu !")
                    return False

            # Tour des ennemis
            for ennemi in ennemis:
                if ennemi.est_vivant():
                    print(f"\n--- Tour {tour} - Tour de {ennemi.nom} ---")
                    ennemi.attaquer(self.personnage)
                    self.afficher_points_de_vie()

                    if not self.personnage.est_vivant():
                        print("Vous avez été vaincu !")
                        return False

            if not joueur_commence:
                # Tour du joueur après le tour des ennemis
                print(f"\n--- Tour {tour} - Tour du Joueur ---")
                choix_action = self.personnage.choix_action()
                if choix_action in ["attaque_lourde", "attaque_legere"]:
                    cible = self.personnage.choisir_cible(ennemis)
                    if cible:
                        self.personnage.attaquer(cible, type_attaque=choix_action)
                elif choix_action == "passer":
                    print(f"{self.personnage.nom} passe son tour.")
                    joueur_commence = True  # Passer le tour au tour du joueur

                self.afficher_points_de_vie()

                if not self.personnage.est_vivant():
                    print("Vous avez été vaincu !")
                    return False

            tour += 1  # Incrémenter le compteur de tour

        print("Tous les ennemis ont été vaincus !")
        return True


    def menu_de_combat(self, ennemis):
        """Affiche le menu de combat et permet au joueur de choisir une action."""
        while True:  # Boucle jusqu'à ce que l'utilisateur fasse un choix valide
            print("Menu de Combat:")
        print("1. Attaque légère")
        print("2. Attaque lourde")
        print("3. Utiliser un objet")
        print("4. Passer son tour")

        choix = input("Choisissez une action (1/2/3/4) : ")

        if choix == "1":
            cible = self.choisir_cible(ennemis)
            if cible:
                return ("attaque_legere", cible)
        elif choix == "2":
            cible = self.choisir_cible(ennemis)
            if cible:
                return ("attaque_lourde", cible)
        elif choix == "3":
            return ("utiliser_objet", self.menu_inventaire_combat())
        elif choix == "4":
            return "passer"
        else:
            print("Choix invalide. Veuillez choisir une action valide.")



def choisir_cible(self, ennemis):
    """Permet au joueur de choisir une cible parmi les ennemis présents."""
    if not ennemis:
        print("Il n'y a pas d'ennemis présents.")
        return None

    print("Choisissez une cible :")
    for i, ennemi in enumerate(ennemis, start=1):
        print(f"{i}. {ennemi.nom}")

    while True:
        choix_cible = input("Sélectionnez un numéro de cible : ")
        if choix_cible.isdigit():
            choix_cible = int(choix_cible)
            if 1 <= choix_cible <= len(ennemis):
                return ennemis[choix_cible - 1]
        print("Choix de cible invalide. Veuillez choisir un numéro de cible valide.")



    def menu_inventaire_combat(self):
        """Affiche le menu de l'inventaire de combat et permet au joueur de choisir un objet."""
        print("Inventaire de Combat:")
        # Afficher les objets de l'inventaire du joueur ici

        choix = input("Choisissez un objet (1/2/3/...) ou '0' pour revenir : ")

        # Traitez le choix de l'objet ici en fonction de l'inventaire du joueur
        # Assurez-vous de gérer les cas où le joueur choisit de revenir

        return choix  # Remplacez cette ligne avec le traitement réel de l'objet


    def mener_combat(self):
        tour = 1
        ennemis_present = any(e.est_vivant() for e in self.ennemis)

        while self.personnage.est_vivant() and ennemis_present:
            print(f"\n--- Tour {tour} ---")
            tour_termine = False
            while not tour_termine:
                if ennemis_present:
                    self.menu_de_combat()  # Ouvre le menu de combat

            # Choix et exécution de l'action du personnage
            choix_action = self.personnage.choix_action()
            if choix_action in ["attaque_lourde", "attaque_legere"]:
                cible = self.personnage.choisir_cible(self.ennemis)
                if cible:
                    self.personnage.attaquer(cible, type_attaque=choix_action)
            elif choix_action == "passer":
                print(f"{self.personnage.nom} passe son tour.")
                tour_termine = True
            elif choix_action == "objet":
                self.menu_inventaire_combat()  # Ouvre le menu de l'inventaire de combat

            # Afficher les points de vie après chaque action
            self.afficher_points_de_vie()

            if not self.personnage.est_vivant():
                print("Vous avez été vaincu !")
                return False  # Fin du combat en cas de défaite du joueur

            # Tour des ennemis
            for ennemi in self.ennemis:
                if ennemi.est_vivant():
                    ennemi.attaquer(self.personnage)

            # Afficher les points de vie après le tour des ennemis
            self.afficher_points_de_vie()

            if not self.personnage.est_vivant():
                print("Vous avez été vaincu !")
                return False  # Fin du combat en cas de défaite du joueur

            tour += 1  # Incrémenter le compteur de tour

        # Le personnage récupère 3 points d'action à la fin de son tour
        self.personnage.restaurer_points_d_action()

        ennemis_present = any(e.est_vivant() for e in self.ennemis)  # Vérifier à nouveau la présence d'ennemis

        print("Tous les ennemis ont été vaincus !")
        return True





class DonjonRPG:
    def __init__(self):
        self.obtenir_nom_salle
        self.salle_compteur
        self.salle_actuelle
        self.salles
        self.ajouter_historique_salles
        self.compteur_etage = 1
        self.salle_bonus = False  # Pour suivre si la salle bonus doit être ajoutée
        self.compteur_salle = 0
        self.salles = []
        self.historique_salles = []
        self.salles_visitees = set()
        self.generer_etage()  # Générer le premier étage dès l'initialisation
        self.compteur_squelette = 0  # Compteur pour les squelettes
        self.compteur_gobelin = 0    # Compteur pour les gobelins
        self.naviguer
    
    def generer_ennemis(self):
        """Génère des ennemis pour une salle."""
        ennemis = []
        roll = random.randint(1, 10)
        if roll == 1:
            return ennemis  # Pas d'ennemis
        elif 2 <= roll <= 3:
            nombre_ennemis = 1
        elif 4 <= roll <= 5:
            nombre_ennemis = 2
        elif 6 <= roll <= 7:
            nombre_ennemis = 3
        elif 8 <= roll <= 9:
            nombre_ennemis = 4
        else:
            nombre_ennemis = 1  # Un boss, à implémenter

        for _ in range(nombre_ennemis):
            ennemi = self.creer_ennemi()
            ennemis.append(ennemi)

        return ennemis



    def creer_ennemi(self):
        """Crée un ennemi unique."""
        type_ennemi = random.choice([Squelette, Gobelin])
        if type_ennemi == Squelette:
            self.compteur_squelette += 1
            return Squelette(f"Squelette {self.compteur_squelette}")
        else:
            self.compteur_gobelin += 1
            return Gobelin(f"Gobelin {self.compteur_gobelin}")

    def generer_salle(self):
        """Génère une salle aléatoire avec un nom et des caractéristiques."""
        nom_salle = self.obtenir_nom_salle()
        salle = {
            "nom": nom_salle,
            "tresor": random.choice([True, False]),
            "énigme": random.choice([True, False])
        }
        return salle

  

    def obtenir_nom_salle(self):
        """Retourne un nom aléatoire pour une salle."""
        noms_salles = ["La Crypte des Murmures", "Le Hall des Ténèbres", "La Chambre du Sacrifice", ...]  # Liste complète des noms
        return random.choice(noms_salles)
    


    def generer_etage(self):
        """Génère un étage avec des salles et une salle bonus tous les 10 étages."""
        nombre_salles = 7  # Nombre de salles par défaut

        if self.compteur_etage % 10 == 0:
            # Ajoutez une salle bonus tous les 10 étages
            nombre_salles += 1
            self.salle_bonus = True
        else:
            self.salle_bonus = False

        self.salles = [self.generer_salle() for _ in range(nombre_salles)]
        self.compteur_salle = 0

        
    
    def afficher_etage_actuel(self):
        """Affiche l'étage actuel du donjon."""
        print(f"Vous êtes actuellement à l'étage {self.etage_actuel}.")



    def etage(self, etage):
        """Ajoute un nouvel étage au donjon."""
        self.etages.append(etage)



    def compteur_salle(self):
        """Incrémente le compteur de salle."""
        self.compteur_salle += 1

    def historique_salles(self, nom_salle):
        """Ajoute une salle à l'historique des salles traversées."""
        self.historique_salles.append(nom_salle)

    def salle_visitee(self, nom_salle):
        """Ajoute une salle à la liste des salles visitées."""
        self.salles_visitees.add(nom_salle)

    def compteur_etage(self):
        """Renvoie le numéro de l'étage actuel."""
        return self.compteur_etage

    def avancer(self):
        if self.compteur_salle < len(self.salles) - 1:
            self.incrementer_compteur_salle()
            salle_actuelle = self.salles[self.compteur_salle]
            self.ajouter_historique_salle(salle_actuelle['nom'])
            print(f"Vous avancez à la salle {self.compteur_salle} de l'étage {self.compteur_etage}.")
        else:
            print("Il n'y a plus de salle à explorer à cet étage.")

            

    def reculer(self):
        if self.compteur_salle > 0:
            self.compteur_salle -= 1
            print(f"Vous retournez à la salle {self.compteur_salle} de l'étage {self.compteur_etage}.")
            return self.entrer_salle(self.compteur_salle)
        else:
            print("Vous êtes à la première salle de cet étage, impossible de reculer davantage.")
            return []



    def monter_etage(self):
    # Vérifie si le compteur de salle est exactement à 6 et le nombre total de salles est 7
        if self.compteur_salle == 6 and len(self.salles) == 7:
            self.compteur_etage += 1
            self.generer_etage()
            print(f"Vous montez à l'étage {self.compteur_etage}.")
    
    def naviguer(self):
        """Permet au joueur de choisir une action de navigation."""
    continuer = True ;# Condition de sortie de la boucle principale

    while compteur_etage < 99:  # Tant que le compteur d'étage est inférieur à 99
        print(f"Vous êtes à l'étage {compteur_etage}, salle {compteur_salle}.")

        # Gestion de la salle actuelle
        salle_actuelle = None

        if compteur_salle < len(Self.salles):
            salle_actuelle = compteur_salle[compteur_salle]

            # Vérifie si la salle a déjà été visitée
            if salle_actuelle['nom'] not in historique_salles:
                historique_salles(salle_actuelle['nom'])
                print(f"Vous entrez dans la salle {salle_actuelle['nom']}.")

                # Génération des ennemis
                ennemis = generer_ennemis()
                if ennemis:
                    print("Des ennemis apparaissent !")
                    combat = Combat(Personnage, ennemis)
                    if not combat.mener_combat():
                        print("Vous avez été vaincu !")
                        continuer = False  # Sortie de la boucle si le joueur est vaincu
                else:
                    print("La salle est vide. Il n'y a pas d'ennemis.")
            else:
                print(f"Vous êtes déjà passé par cette salle {salle_actuelle['nom']}, elle est vide.")

        choix = input("Choisissez une action (1.avancer/2.reculer/3.inspecter"
                      + ("/4.monter" if compteur_salle == 6 else "") + "/5.quitter): ").lower()
        if choix == "avancer":
            if compteur_salle < len(compteur.salles) - 1:
                self.compteur_salle += 1
            else:
                print("Il n'y a plus de salle à explorer à cet étage.")
        elif choix == "reculer" and self.compteur_salle > 0:
            self.compteur_salle -= 1
        elif choix == "monter" and self.compteur_salle == 6:
            self.monter_etage()
        elif choix == "inspecter":
            if salle_actuelle is not None:
                print("Il n'y a rien ici.")
            else:
                print("Vous ne pouvez pas inspecter une salle que vous n'avez pas visitée.")
        elif choix == "quitter":
            continuer = False  # Sortie de la boucle si l'utilisateur choisit de quitter
        else:
            print("Choix invalide.")

    print("Vous avez atteint l'étage 99. La boucle est terminée.")
        


    def entrer_salle(self, joueur):
        salle_actuelle = self.salles[self.compteur_salle]

        # Vérifie si la salle a déjà été visitée
        if salle_actuelle['nom'] not in self.historique_salles:
            self.ajouter_historique_salle(salle_actuelle['nom']) # Ajoute la salle à la liste des salles visitées
            print(f"Vous entrez dans la salle {salle_actuelle['nom']}.")

            # Génération des ennemis
            ennemis = self.generer_ennemis()
            if ennemis:
                print("Des ennemis apparaissent !")
                combat = Combat(joueur, ennemis)
                combat.mener_combat()
            else:
                print("La salle est vide. Il n'y a pas d'ennemis.")
        else:
            print(f"Vous êtes déjà passé par cette salle {salle_actuelle['nom']}, elle est vide.")



  









if __name__ == "__main__":
    # Création du personnage joueur
    joueur = Personnage("Nom du Joueur")  # Remplacez "Nom du Joueur" par le nom souhaité

    # Création du donjon
    donjon = DonjonRPG()

    # Démarrage de la boucle principale du jeu
    while joueur.est_vivant():
        donjon.naviguer()

    print("Fin du jeu.")    