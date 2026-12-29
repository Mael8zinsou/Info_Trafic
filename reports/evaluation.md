# Évaluation de la prévision

Test sur la période du 2026-11-02 au 2026-12-28, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.74 | 0.758 | 0.745 | 0.877 | 0.922 | 0.899 |
| Persistance | 7.86 | 0.681 | 0.664 | 0.856 | 0.856 | 0.856 |
| Semaine précédente | 7.21 | 0.715 | 0.701 | 0.867 | 0.861 | 0.864 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.28 | 0.737 | 0.725 | 0.867 | 0.911 | 0.888 |
| Persistance | 14.53 | 0.496 | 0.48 | 0.728 | 0.727 | 0.727 |
| Semaine précédente | 7.23 | 0.714 | 0.7 | 0.867 | 0.861 | 0.864 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.41 | 0.736 | 0.724 | 0.866 | 0.907 | 0.886 |
| Persistance | 9.94 | 0.63 | 0.615 | 0.816 | 0.816 | 0.816 |
| Semaine précédente | 7.18 | 0.717 | 0.703 | 0.872 | 0.859 | 0.865 |
