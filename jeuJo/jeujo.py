import random

class Joueur:
    def __init__(self, pv):
        self.pv_max = pv
        self.pv = pv
        self.mana_max = 0
        self.mana = 0
        self.xp = 0
        self.niveau = 1
        self.points_a_distribuer = 0
        self.force = 0
        self.vitalite = 0
        self.magie = 0
        self.regeneration_mana = 1
        self.compteur_repos_temp = 0
        self.compteur_repos_permanent = 0
        self.compteur_repos_apres_combat = 0
        self.inventaire = Inventaire()  # Ajout d'un inventaire au joueur

    def augmenter_magie(self, points):
        self.magie += points

    def augmenter_mana(self, points):
        self.mana_max += points * 2
        self.mana += points * 2
        if points % 3 == 0:
            self.regeneration_mana += 1

    def regenerer_mana(self):
        self.mana = min(self.mana + self.regeneration_mana, self.mana_max)

    def se_reposer(self):
        self.pv = self.pv_max
        self.mana = self.mana_max
        self.compteur_repos_temp += 1
        self.compteur_repos_permanent += 1
        self.compteur_repos_apres_combat += 1

    def distribuer_points(self):
        while self.points_a_distribuer > 0:
            print(f"\nVous avez {self.points_a_distribuer} points à distribuer.")
            print("1. Vitalité (+2 PV max)")
            print("2. Force (+1 dégât tous les 2 points)")
            print("3. Magie (+1 dégât tous les 3 points)")
            print("4. Mana (+2 Mana max)")
            choix = input("Choisissez une compétence à améliorer: ")
            
            if choix == '1':
                self.vitalite += 1
                self.pv_max += 2
                print(f"Vitalité augmentée. PV max actuels: {self.pv_max}.")
            elif choix == '2':
                self.force += 1
                print(f"Force augmentée. Force actuelle: {self.force}.")
            elif choix == '3':
                self.magie += 1
                print(f"Magie augmentée. Magie actuelle: {self.magie}.")
            elif choix == '4':
                self.mana += 1
                self.mana_max += 2
                print(f"Mana augmentée. Mana max actuels: {self.mana_max}.") 

            self.points_a_distribuer -= 1


    def est_vivant(self):
        return self.pv > 0

    def attaquer(self, gobelins):
        degats_base = random.randint(1, 3)  # Dégâts de base
        bonus_degats = self.force // 2  # Augmentation des dégâts par la force
        degats = degats_base + bonus_degats
        gobelins_restants = max(gobelins - degats, 0)
        gobelins_vaincus = gobelins - gobelins_restants
        print(f"Vous attaquez et infligez {degats} dégât{'s' if degats > 1 else ''}. Il reste {gobelins_restants} gobelin{'s' if gobelins_restants > 1 else ''}.")

        if gobelins_vaincus > 0:
            self.gagner_xp(2 * gobelins_vaincus)  # Gagner 2 XP pour chaque gobelin vaincu

        return gobelins_restants

    def subir_degats(self, degats):
        self.pv -= degats
        print(f"Vous subissez {degats} dégât{'s' if degats > 1 else ''}. Il vous reste {self.pv} PV.")

    def gagner_xp(self, quantite):
        self.xp += quantite
        print(f"Vous gagnez {quantite} XP. Total XP: {self.xp}")
        self.verifier_montee_niveau()

    def verifier_montee_niveau(self):
        seuil_niveau = 10 * self.niveau  # Seuil d'XP pour monter de niveau
        if self.xp >= seuil_niveau:
            self.niveau += 1
            self.points_a_distribuer += 5  # Points à distribuer à chaque niveau
            print(f"Félicitations ! Vous êtes passé au niveau {self.niveau}. Vous avez {self.points_a_distribuer} points à distribuer.")
            self.distribuer_points()  # Distribuer les points immédiatement après la montée de niveau

    
# Le reste du code reste le même

class Inventaire:
    def __init__(self):
        self.equipements = {
            "casque": None,
            "armure": None,
            "bouclier": None,
            "botte": None,
            "pantalon": None,
            "anneau_gauche": None,
            "anneau_droite": None,
            "amulette": None,
            "arme": None
        }
        self.objets = []

    def ajouter_objet(self, objet):
        self.objets.append(objet)

    def selectionner_potion(self):
        potions = [objet for objet in self.objets if isinstance(objet, Potion)]
        
        if not potions:
            print("Pas de potions dans l'inventaire.")
            return None

        print("Choisissez une potion à utiliser :")
        for i, potion in enumerate(potions, 1):
            print(f"{i}. {potion.nom}")

        print(f"{len(potions) + 1}. Retour")

        choix = input("Entrez le numéro de la potion : ")
        if choix.isdigit():
            choix = int(choix)
            if 1 <= choix <= len(potions):
                return potions[choix - 1]
            else:
                print("Retour au menu précédent.")
                return None
        else:
            print("Choix invalide.")
            return None

    def equiper(self, item):
        if item.type in self.equipements:
            self.equipements[item.type] = item
            if item.type == "arme" and item.deux_mains:
                self.equipements["bouclier"] = None

# Exemple d'objet équipable
class Item:
    def __init__(self, type, nom, deux_mains=False, main=None):
        self.type = type
        self.nom = nom
        self.deux_mains = deux_mains
        self.main = main

# Exemple d'utilisation
inventaire = Inventaire()
epee = Item("arme", "Épée", deux_mains=True)
inventaire.equiper(epee)


class Item:
    def __init__(self, type, nom):
        self.type = type
        self.nom = nom
        # Ajoutez d'autres attributs selon les besoins, comme les statistiques pour les armes et armures

class Potion(Item):
    def __init__(self, nom):
        super().__init__("potion de soin", nom)

    def utiliser(self, joueur):
        pv_rendus = int(joueur.pv_max * 0.4)  # 40% des PV max
        joueur.pv = min(joueur.pv + pv_rendus, joueur.pv_max)  # Ne pas dépasser les PV max
        return pv_rendus
    
class Arme(Item):
    def __init__(self, nom, degats):
        super().__init__("arme", nom)
        self.degats = degats

class Armure(Item):
    def __init__(self, nom, defense):
        super().__init__("armure", nom)
        self.defense = defense


def generer_loot():
    loot = []
    chance = random.random()

    if chance < 0.1:  # 10% de chance pour une potion
        loot.append(Potion("Potion de Vie"))
    elif 0.1 <= chance < 0.2:  # 10% de chance pour une arme
        loot.append(Arme("Épée en acier", 10))
    elif 0.2 <= chance < 0.3:  # 10% de chance pour une armure
        loot.append(Armure("Cuirasse en fer", 5))

    return loot


def utiliser_objet_inventaire(joueur, inventaire):
    print("Sélectionnez un objet à utiliser :")
    for i, objet in enumerate(inventaire.objets, 1):
        print(f"{i}. {objet.nom}")

    choix = input("Votre choix : ")
    if choix.isdigit():
        choix = int(choix) - 1
        if 0 <= choix < len(inventaire.objets):
            objet = inventaire.objets[choix]
            # Implémenter la logique d'utilisation de l'objet
            # Par exemple, si c'est une potion, utilisez-la pour restaurer des PV
            if isinstance(objet, Potion):
                objet.utiliser(joueur)
                inventaire.objets.pop(choix)  # Retirer la potion utilisée
        else:
            print("Choix invalide.")
    else:
        print("Entrée non valide.")


def combat(joueur, nombre_gobelins, inventaire):
    journal_bataille = []  # Journal pour enregistrer les actions du combat

    while nombre_gobelins > 0 and joueur.est_vivant():
        journal_bataille.append(f"\nVous affrontez {nombre_gobelins} gobelin{'s' if nombre_gobelins > 1 else ''}.")
        choix_combat = input("Voulez-vous (1) Attaquer, (2) Utiliser un objet, (3) Lancer un sort ? ")

        if choix_combat == '1':
            degats = joueur.attaquer(nombre_gobelins)
            nombre_gobelins = max(0, nombre_gobelins - degats)
            journal_bataille.append(f"Vous attaquez et infligez {degats} dégâts aux gobelins. Il reste {nombre_gobelins} gobelin{'s' if nombre_gobelins != 1 else ''}.")
            if nombre_gobelins <= 0:
                journal_bataille.append("Tous les gobelins ont été vaincus !")
                break  # Sortir de la boucle si tous les gobelins sont vaincus
        elif choix_combat == '2':
            action_desc = utiliser_objet_inventaire(joueur, inventaire)
            journal_bataille.append(action_desc)
        elif choix_combat == '3':
            cout_mana = 5  # Coût en mana pour un sort hypothétique
            if joueur.mana >= cout_mana:
                joueur.mana -= cout_mana
                base_degats_sort = 10
                degats_sort = base_degats_sort + (joueur.magie // 3)
                nombre_gobelins = max(0, nombre_gobelins - degats_sort)
                journal_bataille.append(f"Vous lancez un sort et infligez {degats_sort} dégâts aux gobelins.")
            else:
                journal_bataille.append("Vous n'avez pas assez de mana pour lancer ce sort.")

        if nombre_gobelins > 0:
            degats_gobelins = random.randint(1, 3) * nombre_gobelins
            joueur.subir_degats(degats_gobelins)
            journal_bataille.append(f"Les gobelins attaquent et vous infligent {degats_gobelins} dégâts.")
            if not joueur.est_vivant():
                break  # Sortir de la boucle si le joueur est vaincu

    joueur.compteur_repos_apres_combat = 0

    return joueur.est_vivant()  # Retourner si le joueur est encore vivant 


def afficher_menu(joueur, salle_actuelle):
    print(f"\nVous êtes dans la salle {salle_actuelle}. Vos points de vie actuels sont de {joueur.pv}/{joueur.pv_max}.")
    print("1. Allez à la salle suivante")
    print("2. Retournez à la salle précédente")
    print("3. Se reposer")
    choix = input("Que voulez-vous faire ? (Entrez 1, 2 ou 3): ")
    return choix

def obtenir_type_salle():
    types_de_salles = ["magique", "piégée", "mystérieuse", "lumineuse", "sombre"]
    return random.choice(types_de_salles)

def decrire_salle(type_salle, nombre_gobelins):
    descriptions = {
        "magique": "La salle brille d'une lumière étrange. Vous vous sentez revigoré.",
        "piégée": "Des flèches sortent soudainement des murs ! Vous esquivez de justesse.",
        "mystérieuse": "Des murmures indistincts vous entourent, mais rien de plus ne se passe.",
        "lumineuse": "La salle est inondée de lumière, révélant des fresques murales magnifiques.",
        "sombre": "Dans l'obscurité, vous avancez prudemment, à l'écoute de tout bruit."
    }
    print(f"Vous entrez dans une salle {type_salle}. {descriptions[type_salle]}")
    if nombre_gobelins > 0:
        print(f"Attention ! {nombre_gobelins} gobelins{'s' if nombre_gobelins > 1 else ''} vous attaque{'nt' if nombre_gobelins > 1 else ''} !")

def generer_gobelins(salle_actuelle, compteur_repos_apres_combat):
    nombre_de_base = random.randint(0, 4)  # Nombre de base de gobelins

    # Augmenter le nombre de gobelins de 1 tous les 3 repos après combat
    if compteur_repos_apres_combat >= 3:
        nombre_de_base += 1

    # Augmentation supplémentaire des gobelins pour les salles 10 à 20
    if 10 <= salle_actuelle :
        augmentation_gobelins = random.randint(3, 8)
        nombre_de_base += augmentation_gobelins

    return nombre_de_base



def naviguer_salles():
    joueur = Joueur(10)  # Initialisation du joueur
    salle_actuelle = 1
    nouvelle_salle = True

    while joueur.est_vivant():
        if nouvelle_salle:
            type_salle = obtenir_type_salle()
            nombre_gobelins = generer_gobelins(salle_actuelle, joueur.compteur_repos_temp)
            decrire_salle(type_salle, nombre_gobelins)
            nouvelle_salle = False
            joueur.regenerer_mana()

        if nombre_gobelins > 0:
            encore_en_vie = combat(joueur, nombre_gobelins, joueur.inventaire)
            nombre_gobelins = 0  # Réinitialiser les gobelins après le combat

            if not encore_en_vie or nombre_gobelins == 0:
                break  # Sortir de la boucle de combat si le joueur est vaincu ou tous les gobelins sont morts

        choix = afficher_menu(joueur, salle_actuelle)

        if choix == '1':
            salle_actuelle += 1
            nouvelle_salle = True
        elif choix == '2' and salle_actuelle > 1:
            salle_actuelle -= 1
            nouvelle_salle = True
        elif choix == '3':
            joueur.se_reposer()
            print(f"Vous vous reposez. Repos après combat: {joueur.compteur_repos_apres_combat}")
        else:
            print("Choix invalide. Veuillez entrer 1, 2 ou 3.")

    if joueur.est_vivant():
        print("Vous avez survécu à l'aventure. Félicitations !")
    else:
        print("Vous avez été vaincu. Fin du jeu.")

# Lancer le jeu
naviguer_salles()