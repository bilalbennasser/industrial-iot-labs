# TP2 - Q2.3 : Comparaison theorique de l'autonomie

capacite = 2000
i_actif = 120
i_veille = 0.01
t_veille = 60

def autonomie(t_actif):
    i_moy = (i_actif * t_actif + i_veille * t_veille) / (
        t_actif + t_veille
    )
    return capacite / i_moy / 24

reference = autonomie(2)

print("COMPARAISON THEORIQUE - ESP32")
print("Duree de veille : 60 secondes\n")

for t in [2, 1.5, 1]:
    duree = autonomie(t)
    gain = (duree / reference - 1) * 100

    print(f"Temps actif suppose : {t} s")
    print(f"Autonomie : {duree:.2f} jours")
    print(f"Gain theorique : {gain:.2f} %\n")
