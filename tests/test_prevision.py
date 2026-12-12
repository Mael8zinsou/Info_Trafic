"""Tests de la prévision : seuils, absence de fuite de la cible, scores."""

import numpy as np
import pandas as pd

from prevision import modele as m


def _mesures(heures=24 * 10):
    t = pd.date_range("2026-11-01", periods=heures, freq="h", tz="UTC")
    lignes = []
    for arc in ("A", "B"):
        k = np.arange(heures, dtype=float) % 60 + (0 if arc == "A" else 1000)
        lignes.append(
            pd.DataFrame(
                {
                    "iu_ac": arc,
                    "t_1h": t,
                    "q": k,
                    "k": k,
                    "etat_trafic": "",
                    "etat_barre": "Ouvert",
                }
            )
        )
    return pd.concat(lignes, ignore_index=True)


def test_seuils_de_la_ville():
    assert list(m.etat([0, 14.9, 15, 29.9, 30, 49.9, 50, 80])) == [
        0,
        0,
        1,
        1,
        2,
        2,
        3,
        3,
    ]


def test_les_variables_ne_voient_que_le_passe():
    k, q, arcs = m.panel(_mesures())
    df = m.exemples(k, q, arcs, [3, 24])
    for _, r in df.sample(50, random_state=0).iterrows():
        t, h, arc = r["t"], r["horizon"], r["iu_ac"]
        assert r["k_t"] == k.loc[t, arc]
        assert r["cible"] == k.loc[t + pd.Timedelta(hours=h), arc]
        # Aucune variable ne porte sur une heure postérieure à T.
        veille = t + pd.Timedelta(hours=h - 24)
        assert veille <= t
        if veille in k.index:
            assert r["k_meme_heure_veille"] == k.loc[veille, arc]
    assert "cible" not in m.VARIABLES
    assert "k_cible" not in m.VARIABLES


def test_capteur_en_panne_exclu():
    mesures = _mesures()
    mesures.loc[5, "etat_barre"] = "Invalide"
    k, _, _ = m.panel(mesures)
    assert np.isnan(k.loc[mesures.loc[5, "t_1h"], "A"])


def test_scores_parfaits_et_alerte():
    vrai = np.array([10.0, 20.0, 35.0, 60.0])
    s = m.scores(vrai, vrai)
    assert s["mae_taux"] == 0 and s["justesse_etat"] == 1 and s["alerte_f1"] == 1
    s = m.scores(vrai, np.array([10.0, 20.0, 10.0, 10.0]))
    assert s["alerte_rappel"] == 0


def test_modele_bat_la_persistance_sur_un_cycle_journalier():
    mesures = _mesures(24 * 20)
    heure = mesures["t_1h"].dt.hour.to_numpy()
    mesures["k"] = 30 + 25 * np.sin(2 * np.pi * heure / 24)
    k, q, arcs = m.panel(mesures)
    df = m.exemples(k, q, arcs, [3])
    reg = (
        m.nouveau_modele(len(arcs))
        .set_params(max_iter=50)
        .fit(df[m.VARIABLES], df["cible"])
    )
    erreur = np.abs(reg.predict(df[m.VARIABLES]) - df["cible"]).mean()
    assert erreur < np.abs(df["k_t"] - df["cible"]).mean()


def test_profil_nocturne_ecarte():
    from prevision.collecter import profils_anormaux

    t = pd.date_range("2026-11-02", periods=48, freq="h", tz="Europe/Paris").tz_convert(
        "UTC"
    )
    heure = t.tz_convert("Europe/Paris").hour
    normal = pd.DataFrame(
        {
            "iu_ac": "A",
            "t_1h": t,
            "k": np.where((heure >= 7) & (heure <= 20), 40.0, 5.0),
        }
    )
    inverse = pd.DataFrame(
        {
            "iu_ac": "B",
            "t_1h": t,
            "k": np.where((heure >= 2) & (heure <= 5), 90.0, 20.0),
        }
    )
    assert profils_anormaux(pd.concat([normal, inverse])) == {"B"}
