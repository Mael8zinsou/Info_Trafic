"""Téléchargement de l'historique horaire des capteurs de trafic parisiens.

Source : jeu « Comptages routiers permanents » de la Ville de Paris (Open Data),
environ 3 000 tronçons, une mesure par heure sur les 13 derniers mois, mis à jour
chaque jour. On ne garde qu'un panel de tronçons souvent saturés : ce sont ceux où
une prévision a un intérêt.

    python -m prevision.collecter            # panel + historique complet
    python -m prevision.collecter --arcs 40  # taille du panel
"""

from __future__ import annotations

import argparse
import io
import json
import sys
from pathlib import Path

import pandas as pd
import requests

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "data" / "trafic"
FICHIER_ARCS = DOSSIER / "arcs.json"
FICHIER_MESURES = DOSSIER / "mesures.parquet"

API = "https://opendata.paris.fr/api/explore/v2.1/catalog/datasets/comptages-routiers-permanents"
TIMEOUT = 120


def choisir_arcs(session: requests.Session, nombre: int) -> list[dict]:
    """Les tronçons qui passent le plus d'heures au-delà de 30 % d'occupation.

    Un seul tronçon par libellé : deux sens d'un même boulevard se ressemblent trop
    pour apporter de la diversité au panel.
    """
    reponse = session.get(
        f"{API}/records",
        params={
            "select": "iu_ac, libelle, count(*) as heures_saturees",
            "where": "k >= 30",
            "group_by": "iu_ac, libelle",
            "order_by": "heures_saturees desc",
            "limit": 100,
        },
        timeout=TIMEOUT,
    )
    reponse.raise_for_status()
    vus, arcs = set(), []
    for r in reponse.json()["results"]:
        if r["libelle"] in vus:
            continue
        vus.add(r["libelle"])
        arcs.append({"iu_ac": str(r["iu_ac"]), "libelle": r["libelle"]})
        if len(arcs) == nombre:
            break

    # Position de chaque tronçon, pour la carte. L'API ne regroupe pas sur un
    # champ géographique : une requête par tronçon, 40 appels au plus.
    for a in arcs:
        reponse = session.get(
            f"{API}/records",
            params={
                "select": "geo_point_2d",
                "where": f'iu_ac = "{a["iu_ac"]}"',
                "limit": 1,
            },
            timeout=TIMEOUT,
        )
        reponse.raise_for_status()
        resultats = reponse.json()["results"]
        p = (resultats[0].get("geo_point_2d") if resultats else None) or {}
        a["lat"], a["lon"] = p.get("lat"), p.get("lon")
    return arcs


def profils_anormaux(mesures: pd.DataFrame) -> set[str]:
    """Tronçons dont l'occupation est plus forte la nuit que le jour.

    Un tronçon fermé la nuit ou un capteur bloqué peut afficher plus de 90 %
    d'occupation entre 3 h et 5 h du matin : ce n'est pas un bouchon, et ces
    tronçons remontaient en tête du classement par heures saturées.
    """
    heure = mesures["t_1h"].dt.tz_convert("Europe/Paris").dt.hour
    nuit = mesures[heure.between(2, 5)].groupby("iu_ac")["k"].mean()
    jour = mesures[heure.between(7, 20)].groupby("iu_ac")["k"].mean()
    return set(nuit[nuit > jour.reindex(nuit.index)].index)


def telecharger(session: requests.Session, arcs: list[dict]) -> pd.DataFrame:
    liste = ", ".join(f'"{a["iu_ac"]}"' for a in arcs)
    reponse = session.get(
        f"{API}/exports/csv",
        params={
            "select": "iu_ac, t_1h, q, k, etat_trafic, etat_barre",
            "where": f"iu_ac in ({liste})",
            "delimiter": ";",
        },
        timeout=600,
    )
    reponse.raise_for_status()
    df = pd.read_csv(io.StringIO(reponse.text), sep=";", dtype={"iu_ac": str})
    df["t_1h"] = pd.to_datetime(df["t_1h"], utc=True)
    return (
        df.sort_values(["iu_ac", "t_1h"])
        .drop_duplicates(["iu_ac", "t_1h"])
        .reset_index(drop=True)
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--arcs", type=int, default=40, help="taille du panel de tronçons"
    )
    parser.add_argument(
        "--garder-panel", action="store_true", help="réutiliser data/trafic/arcs.json"
    )
    args = parser.parse_args(argv)

    DOSSIER.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers["User-Agent"] = (
        "InfoTrafic/2.0 (+https://github.com/Mael8zinsou/Info_Trafic)"
    )

    if args.garder_panel and FICHIER_ARCS.exists():
        arcs = json.loads(FICHIER_ARCS.read_text(encoding="utf-8"))
        mesures = telecharger(session, arcs)
    else:
        # Une marge de candidats, puis on écarte les profils anormaux.
        candidats = choisir_arcs(session, args.arcs + 20)
        mesures = telecharger(session, candidats)
        ecartes = profils_anormaux(mesures)
        arcs = [a for a in candidats if a["iu_ac"] not in ecartes][: args.arcs]
        gardes = {a["iu_ac"] for a in arcs}
        mesures = mesures[mesures["iu_ac"].isin(gardes)].reset_index(drop=True)
        noms = [a["libelle"] for a in candidats if a["iu_ac"] in ecartes]
        print(
            f"Écartés (plus chargés la nuit que le jour) : {', '.join(noms) or 'aucun'}"
        )
        FICHIER_ARCS.write_text(
            json.dumps(arcs, indent=1, ensure_ascii=False), encoding="utf-8"
        )

    mesures.to_parquet(FICHIER_MESURES, index=False)
    print(
        f"{len(arcs)} tronçons, {len(mesures)} mesures, "
        f"du {mesures['t_1h'].min():%d/%m/%Y} au {mesures['t_1h'].max():%d/%m/%Y %H:%M} UTC"
    )
    return 0 if len(mesures) else 1


if __name__ == "__main__":
    sys.exit(main())
