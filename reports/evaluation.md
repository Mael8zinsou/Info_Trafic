# Évaluation de la prévision

Test sur la période du 2026-10-21 au 2026-12-16, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.89 | 0.752 | 0.74 | 0.869 | 0.915 | 0.891 |
| Persistance | 7.73 | 0.686 | 0.669 | 0.853 | 0.853 | 0.853 |
| Semaine précédente | 7.56 | 0.704 | 0.689 | 0.859 | 0.848 | 0.854 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.48 | 0.729 | 0.717 | 0.856 | 0.905 | 0.88 |
| Persistance | 14.33 | 0.501 | 0.486 | 0.721 | 0.722 | 0.721 |
| Semaine précédente | 7.57 | 0.703 | 0.688 | 0.859 | 0.848 | 0.853 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.75 | 0.724 | 0.711 | 0.848 | 0.897 | 0.872 |
| Persistance | 10.42 | 0.616 | 0.6 | 0.792 | 0.797 | 0.795 |
| Semaine précédente | 7.5 | 0.706 | 0.691 | 0.859 | 0.845 | 0.852 |
