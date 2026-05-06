from books import ajouter_livre, lister_livres, rechercher_livre
from loans import emprunter_livre, rendre_livre
from stats import afficher_stats
from storage import charger_donnees, sauvegarder_donnees
import books as b

def afficher_menu():
    # Charger les données au démarrage
    donnees = charger_donnees()
    b.books = donnees["livres"]

    while True:
        print("\n=== BiblioCampus ===")
        print("1. Ajouter un livre")
        print("2. Lister les livres")
        print("3. Rechercher un livre")
        print("4. Emprunter un livre")
        print("5. Rendre un livre")
        print("6. Voir les statistiques")
        print("0. Quitter")

        choix = input("\nVotre choix : ")

        if choix == "1":
            titre = input("Titre : ")
            auteur = input("Auteur : ")
            ajouter_livre(titre, auteur)
            sauvegarder_donnees({"livres": b.books})
            print(f"✅ Livre '{titre}' ajouté.")

        elif choix == "2":
            livres = lister_livres()
            if not livres:
                print("Aucun livre disponible.")
            else:
                print("\n--- Liste des livres ---")
                for i, livre in enumerate(livres):
                    dispo = "Disponible" if livre["disponible"] else "Emprunté"
                    print(f"{i+1}. {livre['titre']} — {livre['auteur']} [{dispo}]")

        elif choix == "3":
            titre = input("Titre à rechercher : ")
            livre = rechercher_livre(titre)
            if livre:
                dispo = "Disponible" if livre["disponible"] else "Emprunté"
                print(f"✅ Trouvé : {livre['titre']} — {livre['auteur']} [{dispo}]")
            else:
                print("❌ Livre non trouvé.")

        elif choix == "4":
            titre = input("Titre du livre à emprunter : ")
            livre = rechercher_livre(titre)
            if livre:
                if emprunter_livre(livre):
                    sauvegarder_donnees({"livres": b.books})
                    print(f"✅ Livre '{titre}' emprunté.")
                else:
                    print("❌ Livre déjà emprunté.")
            else:
                print("❌ Livre non trouvé.")

        elif choix == "5":
            titre = input("Titre du livre à rendre : ")
            livre = rechercher_livre(titre)
            if livre:
                rendre_livre(livre)
                sauvegarder_donnees({"livres": b.books})
                print(f"✅ Livre '{titre}' rendu.")
            else:
                print("❌ Livre non trouvé.")

        elif choix == "6":
            afficher_stats()

        elif choix == "0":
            sauvegarder_donnees({"livres": b.books})
            print("Au revoir ! 👋")
            break

        else:
            print("❌ Choix invalide.")