"""Page publique : la carte des bouchons prévus heure par heure.

python -m prevision.site     # écrit site/index.html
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
    page = MODELE.read_text(encoding="utf-8").replace(
        "__DONNEES__", donnees.replace("</", "<\\/")
    )
    sortie = RACINE / "site"
    sortie.mkdir(exist_ok=True)
    (sortie / "index.html").write_text(page, encoding="utf-8")
    print(f"site/index.html : {len(previsions['troncons'])} tronçons")
    return 0


if __name__ == "__main__":
    sys.exit(main())
