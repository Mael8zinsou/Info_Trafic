"""Modèle de prévision du taux d'occupation, puis de l'état du trafic.

Pourquoi prévoir le taux d'occupation et non l'état directement : l'état publié par
la Ville de Paris n'est qu'un découpage du taux d'occupation (fluide sous 15 %,
pré-saturé jusqu'à 30 %, saturé jusqu'à 50 %, bloqué au-delà). Le modèle de la
version 1 recevait ce taux en entrée et retrouvait les seuils, d'où son 0,99. Ici,
le modèle ne voit que le passé : les mesures jusqu'à l'heure T, et le calendrier de
l'heure visée T + h.

Un seul modèle couvre tous les horizons : l'horizon h est une variable d'entrée.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor

SEUILS = [15.0, 30.0, 50.0]
ETATS = ["Fluide", "Pré-saturé", "Saturé", "Bloqué"]
HORIZONS_ENTRAINEMENT = [1, 2, 3, 4, 6, 8, 12, 16, 20, 24]
FUSEAU = "Europe/Paris"

# Jours fériés en France métropolitaine, couverture des données (2025 à 2027).
FERIES = {
    "2025-11-01", "2025-11-11", "2025-12-25",
    "2026-01-01", "2026-04-06", "2026-05-01", "2026-05-08", "2026-05-14", "2026-05-25",
    "2026-07-14", "2026-08-15", "2026-11-01", "2026-11-11", "2026-12-25",
    "2027-01-01",
}  # fmt: skip

VARIABLES = [
    "arc",
    "horizon",
    "k_t",
    "k_t_1",
    "k_t_2",
    "k_t_3",
    "k_moy_3h",
    "variation_1h",
    "q_t",
    "k_meme_heure_veille",
    "k_meme_heure_semaine",
    "heure_cible",
    "jour_cible",
    "weekend_cible",
    "ferie_cible",
]


def etat(k: np.ndarray | pd.Series) -> np.ndarray:
    """Taux d'occupation vers état, selon les seuils de la Ville de Paris."""
    return np.digitize(np.asarray(k, dtype=float), SEUILS)


def panel(mesures: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, list[str]]:
    """Grilles horaires complètes (heures en lignes, tronçons en colonnes) pour k et q.

    Une mesure d'un capteur en panne (etat_barre différent de « Ouvert ») est
    remplacée par une valeur manquante : on ne veut ni apprendre ni évaluer sur elle.
    """
    m = mesures.copy()
    m.loc[m["etat_barre"].fillna("") != "Ouvert", ["k", "q"]] = np.nan
    index = pd.date_range(m["t_1h"].min(), m["t_1h"].max(), freq="h", tz="UTC")
    k = m.pivot_table(index="t_1h", columns="iu_ac", values="k").reindex(index)
    q = m.pivot_table(index="t_1h", columns="iu_ac", values="q").reindex(index)
    arcs = sorted(k.columns)
    return k[arcs], q.reindex(columns=arcs), arcs


def exemples(
    k: pd.DataFrame,
    q: pd.DataFrame,
    arcs: list[str],
    horizons: list[int],
    origines: pd.DatetimeIndex | None = None,
    avec_cible: bool = True,
) -> pd.DataFrame:
    """Une ligne par (tronçon, heure d'origine T, horizon h).

    Toutes les variables sont connues à l'heure T. Le calendrier porte sur l'heure
    visée, qui est connue à l'avance.
    """
    morceaux = []
    for h in horizons:
        decal = {
            "k_t": k,
            "k_t_1": k.shift(1),
            "k_t_2": k.shift(2),
            "k_t_3": k.shift(3),
            "k_moy_3h": k.rolling(3, min_periods=1).mean(),
            "variation_1h": k - k.shift(1),
            "q_t": q,
            "k_meme_heure_veille": k.shift(24 - h),
            "k_meme_heure_semaine": k.shift(168 - h),
        }
        if avec_cible:
            decal["cible"] = k.shift(-h)
        bloc = pd.concat(
            {nom: df.stack(future_stack=True) for nom, df in decal.items()}, axis=1
        )
        bloc.index.names = ["t", "iu_ac"]
        bloc = bloc.reset_index()
        if origines is not None:
            bloc = bloc[bloc["t"].isin(origines)]
        bloc["horizon"] = h
        morceaux.append(bloc)

    df = pd.concat(morceaux, ignore_index=True)
    cible_locale = (df["t"] + pd.to_timedelta(df["horizon"], unit="h")).dt.tz_convert(
        FUSEAU
    )
    df["t_cible"] = cible_locale
    df["heure_cible"] = cible_locale.dt.hour
    df["jour_cible"] = cible_locale.dt.dayofweek
    df["weekend_cible"] = (df["jour_cible"] >= 5).astype(int)
    df["ferie_cible"] = cible_locale.dt.strftime("%Y-%m-%d").isin(FERIES).astype(int)
    df["arc"] = df["iu_ac"].map({a: i for i, a in enumerate(arcs)})
    if avec_cible:
        df = df.dropna(subset=["cible", "k_t"])
    return df


def nouveau_modele(nb_arcs: int) -> HistGradientBoostingRegressor:
    masque = [v == "arc" for v in VARIABLES]
    return HistGradientBoostingRegressor(
        loss="absolute_error",
        max_iter=400,
        learning_rate=0.08,
        max_leaf_nodes=63,
        min_samples_leaf=40,
        categorical_features=masque,
        random_state=42,
    )


def scores(k_vrai: np.ndarray, k_prevu: np.ndarray) -> dict:
    """Erreur sur le taux, justesse sur l'état, et qualité de l'alerte saturation."""
    e_vrai, e_prevu = etat(k_vrai), etat(k_prevu)
    alerte_vraie, alerte_prevue = e_vrai >= 2, e_prevu >= 2
    vp = int((alerte_vraie & alerte_prevue).sum())
    precision = vp / max(int(alerte_prevue.sum()), 1)
    rappel = vp / max(int(alerte_vraie.sum()), 1)
    f1_par_etat = []
    for c in range(len(ETATS)):
        v, p = e_vrai == c, e_prevu == c
        tp = (v & p).sum()
        f1_par_etat.append(2 * tp / max(v.sum() + p.sum(), 1))
    return {
        "mae_taux": round(float(np.mean(np.abs(k_vrai - k_prevu))), 2),
        "justesse_etat": round(float((e_vrai == e_prevu).mean()), 3),
        "f1_macro_etat": round(float(np.mean(f1_par_etat)), 3),
        "alerte_precision": round(precision, 3),
        "alerte_rappel": round(rappel, 3),
        "alerte_f1": round(2 * precision * rappel / max(precision + rappel, 1e-9), 3),
        "n": int(len(k_vrai)),
    }
