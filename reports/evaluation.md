# Évaluation de la prévision

Test sur la période du 2026-10-22 au 2026-12-17, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.89 | 0.749 | 0.737 | 0.869 | 0.914 | 0.891 |
| Persistance | 7.73 | 0.686 | 0.669 | 0.853 | 0.854 | 0.853 |
| Semaine précédente | 7.54 | 0.705 | 0.689 | 0.859 | 0.849 | 0.854 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.48 | 0.73 | 0.718 | 0.857 | 0.902 | 0.879 |
| Persistance | 14.33 | 0.5 | 0.486 | 0.722 | 0.722 | 0.722 |
| Semaine précédente | 7.55 | 0.704 | 0.689 | 0.859 | 0.849 | 0.854 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.72 | 0.725 | 0.712 | 0.847 | 0.896 | 0.871 |
| Persistance | 10.38 | 0.617 | 0.601 | 0.793 | 0.798 | 0.795 |
| Semaine précédente | 7.48 | 0.706 | 0.692 | 0.86 | 0.844 | 0.852 |
