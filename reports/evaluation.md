# Évaluation de la prévision

Test sur la période du 2026-10-26 au 2026-12-21, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.72 | 0.757 | 0.746 | 0.878 | 0.919 | 0.898 |
| Persistance | 7.8 | 0.682 | 0.666 | 0.854 | 0.854 | 0.854 |
| Semaine précédente | 7.38 | 0.709 | 0.695 | 0.864 | 0.854 | 0.859 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.28 | 0.735 | 0.724 | 0.866 | 0.907 | 0.886 |
| Persistance | 14.44 | 0.497 | 0.482 | 0.724 | 0.724 | 0.724 |
| Semaine précédente | 7.39 | 0.708 | 0.695 | 0.864 | 0.854 | 0.859 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.45 | 0.734 | 0.721 | 0.862 | 0.903 | 0.882 |
| Persistance | 10.1 | 0.622 | 0.608 | 0.807 | 0.811 | 0.809 |
| Semaine précédente | 7.29 | 0.712 | 0.698 | 0.868 | 0.852 | 0.86 |
