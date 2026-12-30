# Évaluation de la prévision

Test sur la période du 2026-11-03 au 2026-12-29, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.72 | 0.759 | 0.747 | 0.879 | 0.92 | 0.899 |
| Persistance | 7.84 | 0.681 | 0.664 | 0.856 | 0.855 | 0.856 |
| Semaine précédente | 7.24 | 0.714 | 0.7 | 0.864 | 0.863 | 0.864 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.25 | 0.738 | 0.726 | 0.867 | 0.91 | 0.888 |
| Persistance | 14.49 | 0.496 | 0.481 | 0.728 | 0.727 | 0.728 |
| Semaine précédente | 7.25 | 0.714 | 0.699 | 0.863 | 0.864 | 0.863 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.39 | 0.736 | 0.724 | 0.865 | 0.905 | 0.885 |
| Persistance | 9.93 | 0.63 | 0.615 | 0.815 | 0.816 | 0.816 |
| Semaine précédente | 7.2 | 0.716 | 0.702 | 0.868 | 0.861 | 0.865 |
