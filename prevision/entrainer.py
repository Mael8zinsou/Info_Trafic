"""Évaluation honnête, entraînement final et prévisions du jour.

    python -m prevision.entrainer

1. Découpage temporel : les 8 dernières semaines servent de test, jamais vues à
   l'entraînement. Aucun mélange aléatoire : on prévoit l'avenir à partir du passé.
2. Le modèle est comparé à deux références naïves, qu'il doit battre pour mériter
   d'exister : la persistance (« dans h heures, ce sera comme maintenant ») et la
   saisonnalité (« ce sera comme à la même heure la semaine dernière »).
3. Le modèle est ré-entraîné sur tout l'historique, puis prévoit les 24 heures qui
   suivent la dernière mesure publiée.

Sorties : reports/evaluation.json, reports/evaluation.md, data/trafic/previsions.json.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from prevision import modele as m

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "data" / "trafic"
RAPPORTS = RACINE / "reports"
MODELES = RACINE / "models"
SEMAINES_TEST = 8
FRACTION_ENTRAINEMENT = 0.4
HORIZONS_EVALUES = [1, 3, 24]


def charger() -> tuple[pd.DataFrame, pd.DataFrame, list[str], list[dict]]:
    mesures = pd.read_parquet(DOSSIER / "mesures.parquet")
    mesures["iu_ac"] = mesures["iu_ac"].astype(str)
    arcs_info = json.loads((DOSSIER / "arcs.json").read_text(encoding="utf-8"))
    k, q, arcs = m.panel(mesures)
    return k, q, arcs, arcs_info


def evaluer(k: pd.DataFrame, q: pd.DataFrame, arcs: list[str]) -> dict:
    debut_test = k.index.max() - pd.Timedelta(weeks=SEMAINES_TEST)
    # 24 h de marge : aucune cible d'entraînement ne tombe dans la période de test.
    origines_train = k.index[k.index < debut_test - pd.Timedelta(hours=24)]
    origines_test = k.index[k.index >= debut_test]

    train = m.exemples(k, q, arcs, m.HORIZONS_ENTRAINEMENT, origines_train)
    train = train.sample(frac=FRACTION_ENTRAINEMENT, random_state=42)
    test = m.exemples(k, q, arcs, HORIZONS_EVALUES, origines_test)

    reg = m.nouveau_modele(len(arcs)).fit(train[m.VARIABLES], train["cible"])
    test["prevu"] = reg.predict(test[m.VARIABLES])

    resultats = {
        "periode_test": [str(debut_test.date()), str(k.index.max().date())],
        "exemples_entrainement": int(len(train)),
        "horizons": {},
    }
    for h in HORIZONS_EVALUES:
        t = test[test["horizon"] == h]
        saison = t.dropna(subset=["k_meme_heure_semaine"])
        resultats["horizons"][str(h)] = {
            "modele": m.scores(t["cible"].to_numpy(), t["prevu"].to_numpy()),
            "persistance": m.scores(t["cible"].to_numpy(), t["k_t"].to_numpy()),
            "semaine_precedente": m.scores(
                saison["cible"].to_numpy(), saison["k_meme_heure_semaine"].to_numpy()
            ),
        }
    return resultats


def rapport_markdown(r: dict) -> str:
    noms = {
        "modele": "Modèle",
        "persistance": "Persistance",
        "semaine_precedente": "Semaine précédente",
    }
    lignes = [
        "# Évaluation de la prévision",
        "",
        f"Test sur la période du {r['periode_test'][0]} au {r['periode_test'][1]}, jamais vue à l'entraînement.",
        "« Alerte » = état saturé ou bloqué (taux d'occupation de 30 % ou plus).",
        "",
    ]
    for h, bloc in r["horizons"].items():
        lignes += [
            f"## Horizon {h} h",
            "",
            "| Méthode | Erreur moyenne (points de taux) | Justesse de l'état | F1 macro | Alerte : précision | Alerte : rappel | Alerte : F1 |",
            "|---|---|---|---|---|---|---|",
        ]
        for cle, s in bloc.items():
            lignes.append(
                f"| {noms[cle]} | {s['mae_taux']} | {s['justesse_etat']} | {s['f1_macro_etat']} "
                f"| {s['alerte_precision']} | {s['alerte_rappel']} | {s['alerte_f1']} |"
            )
        lignes.append("")
    return "\n".join(lignes)


def prevoir(
    k: pd.DataFrame, q: pd.DataFrame, arcs: list[str], arcs_info: list[dict]
) -> dict:
    tout = m.exemples(
        k, q, arcs, m.HORIZONS_ENTRAINEMENT, k.index[k.index < k.index.max()]
    )
    tout = tout.sample(frac=FRACTION_ENTRAINEMENT, random_state=42)
    reg = m.nouveau_modele(len(arcs)).fit(tout[m.VARIABLES], tout["cible"])
    MODELES.mkdir(exist_ok=True)
    joblib.dump(
        {"modele": reg, "arcs": arcs, "variables": m.VARIABLES},
        MODELES / "prevision.joblib",
    )

    derniere = k.index.max()
    futur = m.exemples(
        k, q, arcs, list(range(1, 25)), pd.DatetimeIndex([derniere]), avec_cible=False
    )
    futur["prevu"] = np.clip(reg.predict(futur[m.VARIABLES]), 0, 100)

    infos = {a["iu_ac"]: a for a in arcs_info}
    sortie = []
    for iu_ac, g in futur.sort_values("horizon").groupby("iu_ac"):
        g_etats = m.etat(g["prevu"])
        sortie.append(
            {
                "iu_ac": iu_ac,
                "libelle": infos.get(iu_ac, {}).get("libelle", iu_ac).replace("_", " "),
                "lat": infos.get(iu_ac, {}).get("lat"),
                "lon": infos.get(iu_ac, {}).get("lon"),
                "k_derniere": None
                if pd.isna(g["k_t"].iloc[0])
                else round(float(g["k_t"].iloc[0]), 1),
                "heures": [t.strftime("%Y-%m-%dT%H:%M") for t in g["t_cible"]],
                "taux": [round(float(v), 1) for v in g["prevu"]],
                "etats": [int(e) for e in g_etats],
            }
        )
    return {
        "derniere_mesure": derniere.tz_convert(m.FUSEAU).isoformat(),
        "troncons": sortie,
    }


def main() -> int:
    k, q, arcs, arcs_info = charger()
    print(
        f"{len(arcs)} tronçons, {len(k)} heures, du {k.index.min():%d/%m/%Y} au {k.index.max():%d/%m/%Y}"
    )

    resultats = evaluer(k, q, arcs)
    RAPPORTS.mkdir(exist_ok=True)
    (RAPPORTS / "evaluation.json").write_text(
        json.dumps(resultats, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (RAPPORTS / "evaluation.md").write_text(
        rapport_markdown(resultats), encoding="utf-8"
    )
    print(rapport_markdown(resultats))

    previsions = prevoir(k, q, arcs, arcs_info)
    (DOSSIER / "previsions.json").write_text(
        json.dumps(previsions, ensure_ascii=False), encoding="utf-8"
    )
    print(
        f"Prévisions : {len(previsions['troncons'])} tronçons, depuis {previsions['derniere_mesure']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
