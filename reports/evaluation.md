# Évaluation de la prévision

Test sur la période du 2026-11-06 au 2027-01-01, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.82 | 0.75 | 0.739 | 0.874 | 0.916 | 0.895 |
| Persistance | 7.73 | 0.685 | 0.668 | 0.856 | 0.856 | 0.856 |
| Semaine précédente | 7.19 | 0.716 | 0.701 | 0.866 | 0.863 | 0.865 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.42 | 0.729 | 0.718 | 0.862 | 0.905 | 0.883 |
| Persistance | 14.3 | 0.498 | 0.483 | 0.727 | 0.727 | 0.727 |
| Semaine précédente | 7.2 | 0.715 | 0.7 | 0.866 | 0.863 | 0.865 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.61 | 0.726 | 0.714 | 0.857 | 0.904 | 0.88 |
| Persistance | 9.9 | 0.631 | 0.615 | 0.814 | 0.817 | 0.816 |
| Semaine précédente | 7.16 | 0.718 | 0.703 | 0.872 | 0.863 | 0.868 |
