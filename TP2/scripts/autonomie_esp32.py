# TP2 - Estimation theorique de l'autonomie ESP32

capacite = 2000       # mAh
i_actif = 120         # mA
i_veille = 0.01      # mA
t_actif = 2           # Hypothese en secondes

print("ESTIMATION THEORIQUE - ESP32")
print(f"Temps actif suppose : {t_actif} s")
print(f"Batterie : {capacite} mAh\n")

for periode in [60, 900, 3600]:
    i_moy = (i_actif * t_actif + i_veille * periode) / (
        t_actif + periode
    )

    autonomie_h = capacite / i_moy
    autonomie_j = autonomie_h / 24

    print(f"Veille : {periode // 60} min")
    print(f"Courant moyen : {i_moy:.4f} mA")
    print(f"Autonomie : {autonomie_h:.2f} heures")
    print(f"Autonomie : {autonomie_j:.2f} jours\n")
