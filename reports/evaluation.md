# Évaluation de la prévision

Test sur la période du 2026-10-23 au 2026-12-18, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.9 | 0.75 | 0.738 | 0.867 | 0.916 | 0.891 |
| Persistance | 7.75 | 0.685 | 0.668 | 0.853 | 0.853 | 0.853 |
| Semaine précédente | 7.53 | 0.705 | 0.691 | 0.86 | 0.849 | 0.855 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.49 | 0.728 | 0.716 | 0.856 | 0.904 | 0.879 |
| Persistance | 14.34 | 0.5 | 0.485 | 0.722 | 0.722 | 0.722 |
| Semaine précédente | 7.54 | 0.704 | 0.69 | 0.86 | 0.849 | 0.855 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.59 | 0.73 | 0.718 | 0.859 | 0.897 | 0.878 |
| Persistance | 10.13 | 0.623 | 0.608 | 0.809 | 0.799 | 0.804 |
| Semaine précédente | 7.48 | 0.706 | 0.692 | 0.864 | 0.848 | 0.856 |
