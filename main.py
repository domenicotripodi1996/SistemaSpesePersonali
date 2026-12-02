from database import crea_database, gestione_categorie, inserisci_spesa, definisci_budget, visualizza_report

# Creazione del database
crea_database()

# Messaggio di benvenuto
print("--------------------------------")
print(" SISTEMA SPESE PERSONALI")
print("--------------------------------")

print("Benvenuto nel sistema di gestione")
print("delle spese personali e del budget!")

# Ciclo principale
while True:

    print("\n-------------------------")
    print(" SISTEMA SPESE PERSONALI")
    print("-------------------------")
    print("1. Gestione Categorie")
    print("2. Inserisci Spesa")
    print("3. Definisci Budget Mensile")
    print("4. Visualizza Report")
    print("5. Esci")
    print("-------------------------")

    scelta = input("Inserisci la tua scelta: ")

    match scelta:

        case "1":
            gestione_categorie()
        case "2":
             inserisci_spesa()
        case "3":
             definisci_budget()
        case "4":
             visualizza_report()
        case "5":
            print("Grazie per aver utilizzato il programma!")
            break

        case _:
            print("Scelta non valida. Riprovare.")
