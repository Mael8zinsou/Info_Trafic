# InfoTrafic : prévoir les bouchons parisiens

[![Prévision quotidienne](https://github.com/Mael8zinsou/Info_Trafic/actions/workflows/prevision.yml/badge.svg)](https://github.com/Mael8zinsou/Info_Trafic/actions/workflows/prevision.yml)
[![CI MLOps](https://github.com/Mael8zinsou/Info_Trafic/actions/workflows/ci-cd.yaml/badge.svg?branch=Prod)](https://github.com/Mael8zinsou/Info_Trafic/actions/workflows/ci-cd.yaml)
![Python](https://img.shields.io/badge/python-3.11-blue.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.5.1-F7931E?logo=scikitlearn&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)

**Quel axe parisien sera saturé dans 1 heure, 3 heures, demain à la même heure ? Prévision de l'état du trafic sur 40 axes souvent saturés, à partir des capteurs Open Data de la Ville de Paris, ré-entraînée et publiée chaque jour.**

> **Démo en ligne : [mael8zinsou.github.io/Info_Trafic](https://mael8zinsou.github.io/Info_Trafic/)**, la carte des bouchons prévus heure par heure.

## En 30 secondes

La Ville de Paris publie chaque jour, pour environ 3 000 tronçons, le taux d'occupation de la chaussée heure par heure. InfoTrafic télécharge 13 mois de cet historique, apprend comment le trafic évolue d'heure en heure sur 40 axes souvent saturés (périphérique, quais, grands boulevards, portes), et prévoit l'état des 24 heures suivantes.

Un livreur, un service de transport ou un simple automobiliste n'a que faire de l'état du trafic à l'instant : il le voit déjà. Ce qui l'intéresse, c'est ce qui l'attend.

## Le résultat, sans maquillage

Test sur les 8 dernières semaines (16/10 au 11/12/2026), jamais vues à l'entraînement. Le modèle doit battre deux références de bon sens pour mériter d'exister.

**Erreur moyenne sur le taux d'occupation**, en points (plus bas = mieux) :

| Méthode | à 1 h | à 3 h | à 24 h |
|---|---|---|---|
| **Modèle** | **6,1** | **6,7** | **6,9** |
| « Comme maintenant » (persistance) | 7,7 | 14,2 | 10,4 |
| « Comme la semaine dernière à la même heure » | 8,0 | 8,0 | 7,8 |

**Alerte saturation** (état saturé ou bloqué) : F1 de 0,88 à 1 h et 0,87 à 3 h et 24 h, contre 0,85 au mieux pour les références. Le modèle laisse passer environ un bouchon sur dix.

Le détail par horizon (justesse de l'état, F1 par classe, précision et rappel de l'alerte) est dans [reports/evaluation.md](reports/evaluation.md), régénéré à chaque entraînement.

**Ce que ces chiffres ne disent pas.** À 24 h, l'avance sur « la semaine dernière » est réelle mais faible : le trafic parisien est très régulier, et ce que le modèle ne voit pas (météo, grèves, événements, vacances scolaires) fait l'essentiel de l'erreur restante. C'est la prochaine piste.

## L'histoire de ce projet : un 0,99 trop beau

La première version de ce projet classait l'état du trafic avec **0,99 d'accuracy**. C'était faux, et c'est la leçon la plus utile du projet.

L'état publié par la Ville (fluide, pré-saturé, saturé, bloqué) n'est qu'un découpage du taux d'occupation par seuils fixes : 15 %, 30 % et 50 %. Or le taux d'occupation faisait partie des variables d'entrée. Le modèle ne prédisait rien : il retrouvait trois seuils. Un arbre de décision qui ne regarde que ce taux atteint 0,999 sur les mêmes données. En plus, il « prédisait » l'état à l'instant même de la mesure, alors que cet état est déjà publié.

La refonte (décembre 2026) corrige les deux défauts :

* **Le modèle ne voit que le passé.** Les variables sont toutes connues à l'heure T (taux des 3 dernières heures, tendance, débit, même heure la veille et la semaine précédente) plus le calendrier de l'heure visée (heure, jour, week-end, jour férié).
* **Il prévoit l'avenir.** La cible est le taux d'occupation à T + h, converti ensuite en état par les seuils de la Ville. Un seul modèle couvre tous les horizons de 1 à 24 h, l'horizon étant une variable d'entrée.
* **L'évaluation est temporelle.** Découpage par date, sans mélange aléatoire, avec 24 heures de marge entre entraînement et test, et toujours face à des références naïves.
* **Les capteurs suspects sont écartés.** Un tronçon plus chargé la nuit que le jour (fermeture nocturne ou capteur bloqué, comme La Chapelle à plus de 90 % entre 3 h et 6 h) n'est pas un bouchon : il est retiré du panel.
* **Un test automatisé vérifie l'absence de fuite** : aucune variable ne porte sur une heure postérieure à T ([tests/test_prevision.py](tests/test_prevision.py)).

## Comment ça tourne

```
Open Data Paris ──▶ prevision/collecter.py ──▶ prevision/entrainer.py ──▶ prevision/site.py ──▶ GitHub Pages
 (API, 13 mois,       40 axes les plus           évaluation, puis           carte Leaflet
  mise à jour          souvent saturés            ré-entraînement            heure par heure
  quotidienne)                                    et prévisions 24 h
```

Le tout s'exécute chaque matin sur GitHub Actions ([prevision.yml](.github/workflows/prevision.yml)) : tests, téléchargement, évaluation, entraînement, publication du rapport et de la page. Aucun serveur à maintenir.

Modèle : `HistGradientBoostingRegressor` de scikit-learn, perte absolue, axe traité comme variable catégorielle, valeurs manquantes gérées nativement (un capteur en panne ne fait ni apprendre ni évaluer).

```bash
pip install pandas pyarrow scikit-learn==1.5.1 joblib requests
python -m prevision.collecter     # environ 400 000 mesures
python -m prevision.entrainer     # évaluation + prévisions, quelques minutes
python -m prevision.site          # site/index.html
```

## La chaîne MLOps

La première version a aussi posé une chaîne de mise en production complète, toujours en place : serving FastAPI multi-version avec bascule blue-green sans redémarrage, shadow testing, métriques Prometheus et tableau de bord Grafana provisionné, CI qui ré-entraîne depuis des échantillons versionnés.

> Cette chaîne sert encore les deux modèles de classification de la version 1 (v1 et v2, décrits plus bas). Les y remplacer par le modèle de prévision est la prochaine étape : l'architecture, pensée pour faire cohabiter plusieurs versions, s'y prête directement.

```bash
docker compose -p infotraf up -d --build serving prometheus grafana
python scripts/load_test.py --duration 120 --rps 5
# Grafana : http://localhost:3000/d/infotrafic-serving · Swagger : http://localhost:8001/docs
```

![Dashboard Grafana ML serving](assets/grafana-dashboard.png)


<details>
<summary><strong>Détail de la chaîne MLOps et des modèles de la version 1</strong></summary>

### Architecture

```mermaid
flowchart LR
    subgraph Sources
        OD[Open Data Paris<br/>capteurs trafic CSV]
    end

    subgraph Pipeline ["Pipeline conteneurisé (Docker Compose)"]
        ETL[ETL<br/>auto-détection encodage<br/>feature engineering]
        T1[Train v1<br/>baseline]
        T2[Train v2<br/>drift-aware]
        CMP[Compare + Registry<br/>registry.json]
    end

    subgraph Serving ["Serving multi-version"]
        API[FastAPI<br/>:8001]
        ACT["active_model.json<br/>switch blue-green"]
        V1[(model_v1)]
        V2[(model_v2)]
    end

    subgraph Observability ["Observabilité"]
        PROM[Prometheus<br/>:9090<br/>scrape 5s]
        GRAF[Grafana<br/>:3000<br/>dashboard auto-provisionné]
    end

    subgraph CI ["GitHub Actions"]
        TR[Job: train<br/>reproduit les .joblib]
        BP[Job: build-and-push<br/>pytest + smoke + Docker Hub]
    end

    OD --> ETL --> T1 --> CMP
    ETL --> T2 --> CMP
    CMP --> V1
    CMP --> V2
    V1 -.chargé.-> API
    V2 -.chargé.-> API
    ACT --> API
    API -- /metrics --> PROM --> GRAF
    TR -.artifacts.-> BP
```

Trois couches faiblement couplées - le training écrit des artefacts, le serving les lit, le monitoring scrape l'API. Pas de couplage runtime entre training et serving.


### Stack technique

| Couche | Technologies |
| --- | --- |
| **Data engineering** | pandas 2.2 · pyarrow · auto-détection d'encodage CSV |
| **ML training** | scikit-learn 1.5.1 · joblib 1.4.2 · LogisticRegression + ColumnTransformer |
| **Serving** | FastAPI · Pydantic (aliases noms FR) · Uvicorn · APIKeyHeader auth |
| **Conteneurisation** | Docker · Docker Compose · Dockerfiles dédiés par service |
| **Observability** | prometheus-fastapi-instrumentator 7 · Prometheus 2.55 · Grafana 11.3 |
| **CI/CD** | GitHub Actions · 2 jobs (train / build-and-push) · Docker Hub · upload-artifact v4 |
| **Tests** | pytest 8.3 · FastAPI TestClient · httpx 0.28 |
| **Knowledge graph** | [graphify](https://github.com/safishamsi/graphify) (54 nodes, 14 communautés, dans `graphify-out/`) |

#### Pourquoi chaque brique compte

##### Data Engineering - ETL robuste sur des données réelles
L'ETL [auto-détecte l'encodage](src/etl/app.py) (UTF-8 BOM, UTF-8, ISO-8859-1) parce qu'Open Data n'est pas toujours propre. Les CSV sont historisés à chaque run dans `data/processed/history/` pour l'audit. Le feature engineering crée les features temporelles (`heure`, `jour_semaine`, `is_weekend`) et extrait lat/lon d'un champ `geo_point_2d` packé.

##### ML - deux modèles concurrents, une stratégie anti-drift
v1 est la baseline (haute accuracy sur données propres). v2 ajoute la feature catégorielle `Etat arc` pour que le modèle puisse se méfier quand un capteur est en panne. Les deux livrent ensemble ; `active_model.json` décide lequel sert `/predict`. Voir [docs/projet_academique.md](docs/projet_academique.md#3-entraînement--retraining).

##### Serving - blue-green deployment sans redémarrage
[`get_active_version()`](serving/app.py) relit `active_model.json` à chaque requête. Basculer v1 → v2 c'est `echo '{"active":"v2"}' > models/active_model.json` - instantané, pas de rolling restart, pas de perte de trafic.

##### Observability - 4 métriques ML custom, dashboard provisionné
Le serving expose [`/metrics`](http://localhost:8001/metrics) avec `ml_predictions_total`, `ml_prediction_latency_seconds`, `ml_active_model`, `ml_shadow_disagreements_total`. Grafana charge le dashboard depuis `monitoring/grafana/dashboards/` au boot - pas d'import manuel. Runbook complet : [docs/monitoring.md](docs/monitoring.md).

##### CI/CD - entièrement reproductible
La CI a deux jobs. Le premier (`train`) lance l'ETL sur les samples versionnés, entraîne v1 + v2, et upload les fichiers `.joblib` en artefacts. Le second (`build-and-push`) les télécharge, lance pytest (10 tests), démarre le container serving, smoke-test `/health`, puis build et push l'image de training sur Docker Hub. **Depuis un clone propre, toute la stack peut être rebuildée par GitHub Actions seul.**


### Ce que fait la CI à chaque push sur `Prod`

```
┌─────────────────────────────────┐    artefacts     ┌────────────────────────────────────┐
│ Job 1: train                    │ ───────────────▶ │ Job 2: build-and-push              │
│ • ETL sur samples versionnés    │  models/*.joblib │ • download artefacts               │
│ • train v1 (baseline)           │  registry.json   │ • pytest tests/ (schemas/models/API)│
│ • train v2 (drift-aware)        │                  │ • démarre serving, curl /health    │
│ • compare + registry            │                  │ • docker build + push Docker Hub   │
│ • upload-artifact (30j)         │                  │                                    │
└─────────────────────────────────┘                  └────────────────────────────────────┘
            ~2 min                                                  ~3 min
```

Les deux jobs doivent passer pour que le badge reste vert. Run en cours : voir l'[onglet Actions](https://github.com/Mael8zinsou/Info_Trafic/actions).


### Structure du dépôt

```
InfoTrafic/
├── .github/workflows/ci-cd.yaml      # CI 2 jobs : train → build-and-push
├── data/samples/                     # CSV Open Data versionnés (reproductibilité CI)
├── docker/                           # Un Dockerfile par service + requirements
├── docker-compose.yml                # Serving + stack monitoring
├── docs/                             # Architecture, ETL, serving, monitoring, gouvernance
│   ├── monitoring.md                 # Runbook Prometheus + Grafana
│   ├── projet_academique.md          # Contexte académique (YNOV)
│   └── README.en.md                  # Version anglaise du présent README
├── monitoring/
│   ├── prometheus/prometheus.yml     # Config scrape 5s
│   └── grafana/                      # Provisioning datasource + dashboard
├── scripts/
│   ├── load_test.py                  # Générateur de trafic synthétique
│   └── shadow_test.py                # Runner conteneurisé pour comparer v1/v2
├── serving/
│   ├── app.py                        # App FastAPI avec 4 métriques ML
│   └── schemas.py                    # Pydantic avec aliases FR
├── src/
│   ├── etl/                          # ETL avec auto-détection d'encodage
│   ├── training/                     # train v1/v2 + compare + evaluate
│   └── utils/                        # log_utils, ml_utils, S3
└── tests/                            # 10 tests pytest (schemas, models, API)
```


### Documentation détaillée

| Doc | Contenu |
| --- | --- |
| [docs/architecture.md](docs/architecture.md) | Architecture détaillée et flux de données |
| [docs/etl.md](docs/etl.md) | Pipeline ETL et gestion de la dérive |
| [docs/serving_api.md](docs/serving_api.md) | Endpoints API, shadow testing, blue-green |
| [docs/monitoring.md](docs/monitoring.md) | Prometheus + Grafana - runbook complet |
| [docs/run_local.md](docs/run_local.md) | Guide d'exécution local |
| [docs/Docker.md](docs/Docker.md) | Stratégie de conteneurisation |
| [docs/registre_ia.md](docs/registre_ia.md) | Registre IA / RGPD |
| [docs/gouvernance_ia.md](docs/gouvernance_ia.md) | Gouvernance IA, procédures de rollback |
| [docs/difficultes_et_ameliorations.md](docs/difficultes_et_ameliorations.md) | Post-mortem + roadmap |
| [docs/projet_academique.md](docs/projet_academique.md) | Contexte académique (YNOV) |
| [docs/README.en.md](docs/README.en.md) | English version of this README |

</details>

## Limites et prochaines étapes

* **Brancher la prévision sur le serving FastAPI**, en v3, avec le même shadow testing face à la persistance.
* **Variables externes** : météo, vacances scolaires, grèves et événements, pour gagner sur l'horizon 24 h.
* **Fraîcheur** : la Ville publie avec un jour de décalage, donc les prévisions partent de la dernière mesure publiée (minuit). Un flux temps réel rendrait l'horizon 1 h réellement exploitable.
* **Déploiement cloud (AWS)** : fichier Compose prêt ([docker-compose.aws.yml](docker-compose.aws.yml)), déploiement non finalisé.
* La [version anglaise](docs/README.en.md) décrit encore la version 1.

## Auteur

**Maël Mike Zinsou**, Data Engineer · [LinkedIn](https://www.linkedin.com/in/mael-mike-zinsou-data-engineer/)

**Projet d'équipe à l'origine.** La version 1 est le projet fil rouge du M2 *Industrialisation de l'IA dans le Cloud* (YNOV), mené en binôme ; le dépôt de l'équipe est [Ivan-Mustiere/Info_Trafic](https://github.com/Ivan-Mustiere/Info_Trafic). Ce dépôt en est la reprise en version portfolio, et la refonte en prévision (décembre 2026) y a été menée avec l'aide d'un assistant IA. Contexte académique : [docs/projet_academique.md](docs/projet_academique.md).
