# Évaluation de la prévision

Test sur la période du 2026-10-27 au 2026-12-22, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.71 | 0.759 | 0.747 | 0.88 | 0.919 | 0.899 |
| Persistance | 7.8 | 0.682 | 0.665 | 0.855 | 0.855 | 0.855 |
| Semaine précédente | 7.34 | 0.711 | 0.697 | 0.867 | 0.856 | 0.861 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.27 | 0.738 | 0.726 | 0.867 | 0.909 | 0.887 |
| Persistance | 14.43 | 0.497 | 0.482 | 0.726 | 0.726 | 0.726 |
| Semaine précédente | 7.35 | 0.71 | 0.696 | 0.866 | 0.856 | 0.861 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.44 | 0.733 | 0.721 | 0.862 | 0.903 | 0.882 |
| Persistance | 10.02 | 0.625 | 0.611 | 0.81 | 0.813 | 0.811 |
| Semaine précédente | 7.29 | 0.712 | 0.698 | 0.868 | 0.853 | 0.861 |
