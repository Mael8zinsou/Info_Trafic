# Évaluation de la prévision

Test sur la période du 2026-10-17 au 2026-12-12, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.97 | 0.746 | 0.734 | 0.862 | 0.914 | 0.888 |
| Persistance | 7.7 | 0.686 | 0.67 | 0.852 | 0.853 | 0.852 |
| Semaine précédente | 7.8 | 0.697 | 0.681 | 0.852 | 0.845 | 0.849 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.59 | 0.724 | 0.711 | 0.848 | 0.903 | 0.875 |
| Persistance | 14.24 | 0.502 | 0.488 | 0.72 | 0.721 | 0.72 |
| Semaine précédente | 7.8 | 0.696 | 0.681 | 0.852 | 0.845 | 0.849 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.85 | 0.719 | 0.706 | 0.843 | 0.895 | 0.868 |
| Persistance | 10.4 | 0.616 | 0.6 | 0.794 | 0.795 | 0.795 |
| Semaine précédente | 7.74 | 0.698 | 0.683 | 0.855 | 0.842 | 0.849 |
