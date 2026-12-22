import json
from pathlib import Path

FICHIER_TACHES = Path("taches.json")


def charger_taches():
    if FICHIER_TACHES.exists():
        try:
            with FICHIER_TACHES.open("r", encoding="utf-8") as fichier:
                return json.load(fichier)
        except (json.JSONDecodeError, OSError):
            print("Impossible de lire la sauvegarde ; une liste vide sera utilisée.")
    return []


def sauvegarder_taches(taches):
    with FICHIER_TACHES.open("w", encoding="utf-8") as fichier:
        json.dump(taches, fichier, ensure_ascii=False, indent=2)


taches = charger_taches()

def afficher_menu():
    print("\n--- Gestionnaire de tâches ---")
    print("1. Afficher les tâches")
    print("2. Ajouter une tâche")
    print("3. Supprimer une tâche")
    print("4. Quitter")

while True:
    afficher_menu()
    choix = input("Choix : ")

    if choix == "1":
        if not taches:
            print("Aucune tâche enregistrée.")
        else:
            for numero, tache in enumerate(taches, start=1):
                print(f"{numero}. {tache}")

    elif choix == "2":
        nouvelle_tache = input("Nouvelle tâche : ").strip()
        if nouvelle_tache:
            taches.append(nouvelle_tache)
            sauvegarder_taches(taches)
            print("Tâche ajoutée.")

    elif choix == "3":
        if not taches:
            print("Aucune tâche à supprimer.")
        else:
            for numero, tache in enumerate(taches, start=1):
                print(f"{numero}. {tache}")

            try:
                numero = int(input("Numéro de la tâche à supprimer : "))

                if 1 <= numero <= len(taches):
                    tache_supprimee = taches.pop(numero - 1)
                    sauvegarder_taches(taches)
                    print(f"Tâche supprimée : {tache_supprimee}")
                else:
                    print("Numéro invalide.")
            except ValueError:
                print("Saisis un numéro valide.")

    elif choix == "4":
        print("Au revoir !")
        break

    else:
        print("Choix invalide.")
