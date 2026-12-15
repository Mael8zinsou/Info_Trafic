# Évaluation de la prévision

Test sur la période du 2026-10-19 au 2026-12-14, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.92 | 0.749 | 0.737 | 0.865 | 0.918 | 0.89 |
| Persistance | 7.72 | 0.686 | 0.67 | 0.852 | 0.853 | 0.852 |
| Semaine précédente | 7.67 | 0.7 | 0.685 | 0.855 | 0.846 | 0.85 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.55 | 0.726 | 0.715 | 0.852 | 0.904 | 0.877 |
| Persistance | 14.29 | 0.501 | 0.487 | 0.72 | 0.722 | 0.721 |
| Semaine précédente | 7.68 | 0.699 | 0.685 | 0.854 | 0.846 | 0.85 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.79 | 0.723 | 0.711 | 0.846 | 0.897 | 0.871 |
| Persistance | 10.49 | 0.613 | 0.598 | 0.791 | 0.795 | 0.793 |
| Semaine précédente | 7.6 | 0.702 | 0.688 | 0.857 | 0.844 | 0.85 |
