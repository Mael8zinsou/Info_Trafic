# Évaluation de la prévision

Test sur la période du 2026-10-25 au 2026-12-20, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.75 | 0.756 | 0.744 | 0.877 | 0.918 | 0.897 |
| Persistance | 7.8 | 0.682 | 0.667 | 0.854 | 0.854 | 0.854 |
| Semaine précédente | 7.43 | 0.708 | 0.693 | 0.863 | 0.853 | 0.858 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.32 | 0.736 | 0.725 | 0.866 | 0.907 | 0.886 |
| Persistance | 14.43 | 0.497 | 0.483 | 0.723 | 0.724 | 0.724 |
| Semaine précédente | 7.44 | 0.707 | 0.693 | 0.863 | 0.853 | 0.858 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.46 | 0.732 | 0.721 | 0.861 | 0.901 | 0.881 |
| Persistance | 9.98 | 0.626 | 0.612 | 0.808 | 0.814 | 0.811 |
| Semaine précédente | 7.34 | 0.71 | 0.696 | 0.866 | 0.85 | 0.858 |
