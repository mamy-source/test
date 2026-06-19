from prettytable import PrettyTable 
from colorama import Fore, init
from dotenv import load_dotenv
from openpyxl import Workbook

import matplotlib

matplotlib.use("TkAgg")


import os

load_dotenv()

APP_NAME = os.getenv("APP_NAME")
ADMIN = os.getenv("DB_USER")

todos = {} #stocker tous les taches dans un dictionnaire
next_id = 1 # Id suivant automatique +1

def afficher_menu():
    print(f"\n{Fore.CYAN} ====== {APP_NAME}======")
    print("1. Ajouter une tache")
    print("2. Voire les taches")
    print("3. Supprimer une tache")
    print("4. Terminer une tache")
    print("5. Exporter en excel")
    print("6. Voire le diagramme")
    print("7. Quitter")

def ajouter_tache():
    #id:1, titre: "cours python", status: "Termine"
    global next_id #utilisation du variable global dans un fonction

    titre = input("Entrer le titre: ") #demander à l'utilisateur 

    todos[next_id] = {
        "title": titre,
        "status": "Non termniné"
    }

    print(Fore.GREEN + "Tache ajoutée avec succès")
    next_id +=1


def afficher_taches():
    if not todos:
        print(Fore.YELLOW + "Aucune tache trouvée")
        return
    table = PrettyTable()
    table.field_names = ["ID","Titre", "Status"]

    for id_tache, tache in todos.items():
        table.add_row([id_tache, tache["title"], tache["status"]])
    
    print(table)


def supprimer_tache():
    try:
        id_tache = int(input("Entrer l'ID à supprimmer: "))
        if id_tache not in todos:
            raise KeyError("Tache introuvable")
        
        del todos[id_tache]

        print(Fore.GREEN + "Tache supprimée.")
    except ValueError:
        print(Fore.RED + "Veuiller entrer l'ID à supprimer")
    except KeyError as e:
        print(Fore.RED + str(e))

def terminer_tache():
    try:
        id_tache = int(input("Entrer l'ID à terminer: "))
        if id_tache not in todos:
            raise KeyError("Tache introuvable")
        
        todos[id_tache]["status"] = "Terminé"

        print(Fore.GREEN + "Tache terminée.")
    except ValueError:
        print(Fore.RED + "Veuiller entrer l'ID à terminer")
    except KeyError as e:
        print(Fore.RED + str(e))

def exporter_excel():

    if not todos:
        print(Fore.YELLOW + "Aucune tâche à exporter.")
        return

    try:

        workbook = Workbook()
        sheet = workbook.active

        sheet.title = "Todo List"

        # En-têtes
        sheet.append([
            "ID",
            "Titre",
            "Status"
        ])

        # Données
        for id_tache, tache in todos.items():

            sheet.append([
                id_tache,
                tache["title"],
                tache["status"]
            ])

        workbook.save("todolist.xlsx")

        print(
            Fore.GREEN +
            "Export Excel réussi : todolist.xlsx"
        )

    except Exception as e:

        print(
            Fore.RED +
            f"Erreur : {e}"
        )




from matplotlib import pyplot as plt
def diagramme_taches():

    #verifier si aucune tache
    if not todos:
        print("Aucune tâche.")
        return

    #variable pour stocker les taches non terminées et terminée
    terminees = 0
    non_terminer = 0

    #Recuperer les valeurs du status dans le dictionnaire todos{}
    for tache in todos.values():

        if tache["status"] == "Terminé":
            terminees += 1
        else:
            non_terminer += 1
    #labels du diagramme
    labels = [
        "Terminées",
        "Non Terminés"
    ]

    #valeur afficher dans le diagramme
    valeurs = [
        terminees,
        non_terminer
    ]

    plt.figure(figsize=(6, 6))

    #diagramme circulaire avec: valeurs en % et labels
    plt.pie(
        valeurs,
        labels=labels,
        autopct="%1.1f%%"
    )

    #titre du diagramme
    plt.title("Répartition des tâches")
    #enregistrer le diagramme en image png
    plt.savefig("diagramme_taches.png")

    #afficher le diagramme sur l'interface graphique GUI
    plt.show()


def main():

    print(Fore.GREEN + f"Bienvenue {ADMIN}")

    while True:
        afficher_menu()

        try:
            choix = int(input("Votre choix: "))

            if choix == 1:
                ajouter_tache()
            elif choix == 2:
                afficher_taches()
            elif choix == 3:
                supprimer_tache()
            elif choix == 4:
                terminer_tache()
            elif choix == 5:
                exporter_excel()
            elif choix == 6:
                diagramme_taches()
            elif choix == 7:
                print(Fore.CYAN + "Au revoir")
                break
            else:
                print(Fore.RED + "Choix invalide")
        except ValueError:
            print(Fore.RED + "Entrez un nombre valide")

if __name__ == "__main__":
    main()


    







