# Évaluation de la prévision

Test sur la période du 2026-11-05 au 2026-12-31, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.73 | 0.755 | 0.744 | 0.88 | 0.918 | 0.898 |
| Persistance | 7.78 | 0.683 | 0.666 | 0.858 | 0.857 | 0.857 |
| Semaine précédente | 7.19 | 0.716 | 0.701 | 0.868 | 0.862 | 0.865 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.29 | 0.732 | 0.721 | 0.865 | 0.909 | 0.887 |
| Persistance | 14.38 | 0.498 | 0.482 | 0.731 | 0.729 | 0.73 |
| Semaine précédente | 7.2 | 0.715 | 0.701 | 0.868 | 0.863 | 0.865 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.4 | 0.733 | 0.721 | 0.862 | 0.905 | 0.883 |
| Persistance | 9.81 | 0.633 | 0.619 | 0.816 | 0.82 | 0.818 |
| Semaine précédente | 7.15 | 0.717 | 0.703 | 0.871 | 0.86 | 0.866 |
