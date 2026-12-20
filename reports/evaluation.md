# Évaluation de la prévision

Test sur la période du 2026-10-24 au 2026-12-19, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.8 | 0.754 | 0.743 | 0.877 | 0.915 | 0.896 |
| Persistance | 7.79 | 0.683 | 0.667 | 0.854 | 0.854 | 0.854 |
| Semaine précédente | 7.52 | 0.705 | 0.691 | 0.862 | 0.851 | 0.856 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.38 | 0.733 | 0.722 | 0.864 | 0.904 | 0.884 |
| Persistance | 14.42 | 0.498 | 0.483 | 0.723 | 0.723 | 0.723 |
| Semaine précédente | 7.52 | 0.705 | 0.691 | 0.862 | 0.851 | 0.856 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.51 | 0.732 | 0.72 | 0.862 | 0.9 | 0.88 |
| Persistance | 10.09 | 0.624 | 0.61 | 0.808 | 0.809 | 0.809 |
| Semaine précédente | 7.42 | 0.707 | 0.693 | 0.865 | 0.849 | 0.857 |
