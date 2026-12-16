# Évaluation de la prévision

Test sur la période du 2026-10-20 au 2026-12-15, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 5.87 | 0.751 | 0.738 | 0.867 | 0.917 | 0.891 |
| Persistance | 7.72 | 0.686 | 0.669 | 0.853 | 0.853 | 0.853 |
| Semaine précédente | 7.59 | 0.703 | 0.688 | 0.858 | 0.848 | 0.853 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.49 | 0.727 | 0.716 | 0.853 | 0.906 | 0.879 |
| Persistance | 14.32 | 0.501 | 0.487 | 0.72 | 0.722 | 0.721 |
| Semaine précédente | 7.61 | 0.702 | 0.687 | 0.857 | 0.848 | 0.853 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.76 | 0.723 | 0.711 | 0.846 | 0.897 | 0.87 |
| Persistance | 10.44 | 0.615 | 0.6 | 0.792 | 0.796 | 0.794 |
| Semaine précédente | 7.53 | 0.704 | 0.69 | 0.858 | 0.845 | 0.851 |
