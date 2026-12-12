# Évaluation de la prévision

Test sur la période du 2026-10-16 au 2026-12-11, jamais vue à l'entraînement.
« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).

## Horizon 1 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.08 | 0.743 | 0.731 | 0.855 | 0.915 | 0.884 |
| Persistance | 7.68 | 0.686 | 0.67 | 0.851 | 0.852 | 0.851 |
| Semaine précédente | 8.02 | 0.69 | 0.675 | 0.841 | 0.844 | 0.842 |

## Horizon 3 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.73 | 0.719 | 0.706 | 0.84 | 0.903 | 0.87 |
| Persistance | 14.18 | 0.504 | 0.49 | 0.718 | 0.72 | 0.719 |
| Semaine précédente | 8.03 | 0.69 | 0.674 | 0.84 | 0.844 | 0.842 |

## Horizon 24 h

| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |
|---|---|---|---|---|---|---|
| Modèle | 6.9 | 0.716 | 0.703 | 0.841 | 0.893 | 0.866 |
| Persistance | 10.39 | 0.616 | 0.599 | 0.796 | 0.788 | 0.792 |
| Semaine précédente | 7.82 | 0.696 | 0.681 | 0.853 | 0.841 | 0.847 |
