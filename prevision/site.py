"""Page publique : la carte des bouchons prévus heure par heure.

python -m prevision.site     # écrit site/index.html (FR) et site/en/index.html (EN)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
MODELE = Path(__file__).resolve().parent / "modele_page.html"


def main() -> int:
    previsions = json.loads(
        (RACINE / "data" / "trafic" / "previsions.json").read_text(encoding="utf-8")
    )
    evaluation = json.loads(
        (RACINE / "reports" / "evaluation.json").read_text(encoding="utf-8")
    )
    donnees = json.dumps(
        {"previsions": previsions, "evaluation": evaluation}, ensure_ascii=False
    )
    modele = MODELE.read_text(encoding="utf-8")
    sortie = RACINE / "site"
    for langue, dossier in (("fr", sortie), ("en", sortie / "en")):
        dossier.mkdir(parents=True, exist_ok=True)
        page = modele.replace("__LANG__", langue).replace(
            "__DONNEES__", donnees.replace("</", "<\\/")
        )
        (dossier / "index.html").write_text(page, encoding="utf-8")
    print(f"site/index.html : {len(previsions['troncons'])} tronçons")
    return 0


if __name__ == "__main__":
    sys.exit(main())
