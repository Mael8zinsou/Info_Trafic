# Évaluation de la prévision

Test sur la période du 2026-11-04 au 2026-12-30, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.7 | 0.755 | 0.743 | 0.878 | 0.92 | 0.898 |
| Persistance | 7.81 | 0.682 | 0.666 | 0.857 | 0.856 | 0.857 |
| Semaine précédente | 7.24 | 0.714 | 0.7 | 0.864 | 0.863 | 0.864 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.29 | 0.733 | 0.721 | 0.864 | 0.909 | 0.886 |
| Persistance | 14.44 | 0.496 | 0.481 | 0.729 | 0.727 | 0.728 |
| Semaine précédente | 7.26 | 0.714 | 0.699 | 0.863 | 0.864 | 0.864 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.36 | 0.735 | 0.723 | 0.868 | 0.903 | 0.885 |
| Persistance | 9.84 | 0.633 | 0.618 | 0.82 | 0.816 | 0.818 |
| Semaine précédente | 7.15 | 0.717 | 0.703 | 0.872 | 0.86 | 0.866 |
