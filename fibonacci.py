import sys

# Functie voor de Fibonacci-reeks
def fibonacci_reeks(n: int):
    """
    Genereert en print de Fibonacci-reeks tot 'n' stappen.
    De reeks start hier met 1, 2, ...
    """
    print(f"\n--- Fibonacci Reeks (n={n}) ---")

    if n <= 0:
        print("Voer een positief getal in.")
        return

    # De reeks start met de eerste twee getallen.
    # We gebruiken 1 en 2 om de voorbeeld-output (1, 2, 3, 5, ...) te matchen.
    a = 1
    b = 2

    # We slaan de reeks op in een lijst om deze later netjes te printen.
    reeks = []

    # De for-loop loopt van 1 tot n (inclusief) om het juiste aantal stappen te genereren.
    for i in range(1, n + 1):
        if i == 1:
            reeks.append(a)
            continue # Ga naar de volgende iteratie

        if i == 2:
            reeks.append(b)
            continue

        # Bereken het volgende getal in de reeks
        volgend_getal = a + b
        reeks.append(volgend_getal)

        # Update a en b voor de volgende iteratie
        a = b
        b = volgend_getal

    # Print de uiteindelijke reeks, gescheiden door komma's en spaties.
    print(", ".join(map(str, reeks)))
    print("-----------------------------------")


# Functie voor de Tafelkaart
def tafelkaart_genereren(n: int):
    """
    Genereert en print een tafelkaart van 1x1 tot nxn.
    """
    print(f"\n--- Tafelkaart (n={n}) ---")

    if n <= 0:
        print("Voer een positief getal in.")
        return

    # De maximale breedte van de getallen in de tabel bepalen
    # Dit zorgt ervoor dat de tabel netjes wordt uitgelijnd.
    # Het grootste getal is n * n.
    veld_breedte = len(str(n * n)) + 2  # +2 voor een beetje extra ruimte

    # De headerrij van de tabel maken
    header = "Tafel van".ljust(veld_breedte) + "".join([str(i).center(veld_breedte) for i in range(1, n + 1)])
    print(header)
    print("-" * len(header)) # Scheidingslijn

    # Buitenste for-loop voor de rijen (Tafel van 1, Tafel van 2, etc.)
    for rij_nummer in range(1, n + 1):
        rij_output = str(rij_nummer).ljust(veld_breedte) # De eerste kolom met het tafelnummer

        # Binnenste for-loop voor de kolommen (de resultaten van de vermenigvuldiging)
        for kolom_nummer in range(1, n + 1):
            resultaat = rij_nummer * kolom_nummer
            # Voeg het resultaat toe, gecentreerd binnen de gedefinieerde veldbreedte
            rij_output += str(resultaat).center(veld_breedte)

        print(rij_output)
    print("-----------------------------------")


# Hoofdgedeelte van het programma om de functies te testen
if __name__ == "__main__":
    # Vraag de gebruiker om input voor de Fibonacci-reeks
    try:
        n_fibonacci = int(input("Voer het aantal stappen (n) voor de Fibonacci-reeks in (bijv. 8): "))
        fibonacci_reeks(n_fibonacci)
    except ValueError:
        print("\nOngeldige invoer voor Fibonacci. Moet een geheel getal zijn.")
        sys.exit(1) # Stop het programma bij foutieve invoer

    # Vraag de gebruiker om input voor de Tafelkaart
    try:
        n_tafelkaart = int(input("\nVoer het maximale getal (n) voor de Tafelkaart in (bijv. 10): "))
        tafelkaart_genereren(n_tafelkaart)
    except ValueError:
        print("\nOngeldige invoer voor Tafelkaart. Moet een geheel getal zijn.")
        sys.exit(1) # Stop het programma bij foutieve invoer