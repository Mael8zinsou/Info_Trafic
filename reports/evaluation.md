# Évaluation de la prévision

Test sur la période du 2026-10-16 au 2026-12-11, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.2 | 0.739 | 0.728 | 0.859 | 0.914 | 0.886 |
| Persistance | 7.78 | 0.686 | 0.67 | 0.855 | 0.856 | 0.855 |
| Semaine précédente | 8.15 | 0.688 | 0.673 | 0.843 | 0.846 | 0.845 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.86 | 0.715 | 0.704 | 0.843 | 0.901 | 0.871 |
| Persistance | 14.33 | 0.507 | 0.493 | 0.728 | 0.73 | 0.729 |
| Semaine précédente | 8.16 | 0.687 | 0.672 | 0.843 | 0.846 | 0.845 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 7.0 | 0.713 | 0.701 | 0.844 | 0.892 | 0.868 |
| Persistance | 10.52 | 0.613 | 0.597 | 0.799 | 0.791 | 0.795 |
| Semaine précédente | 7.94 | 0.693 | 0.679 | 0.856 | 0.844 | 0.85 |
