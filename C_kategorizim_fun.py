def notat_ne_fjale(n) -> str:
    if n < 0 or n > 10:
        return "Jashtë intervalit"
    elif n < 5:
        return "Dobët"
    elif n <= 6.9:
        return "Mjaftueshëm"
    elif n <= 8.9:
        return "Mire"
    else:
        return "Shkëlqyeshëm"

def eshte_abonuar(kodi: str) -> bool:
    return kodi.strip().upper() == "TIK12"

# Testim
nota = float(input("Nota: "))
print(notat_ne_fjale(nota))

kodi = input("Kodi: ")
print("Abonimi:", "Po" if eshte_abonuar(kodi) else "Jo")
