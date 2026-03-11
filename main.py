"""Point d'entrée du jeu de casino."""

import sys

from core.casino import Casino


if __name__ == "__main__":
    try:
        Casino().lancer()
    except KeyboardInterrupt:
        print("\n  Jeu interrompu. À bientôt !")
        sys.exit(0)
