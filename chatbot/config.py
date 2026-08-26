from pathlib import Path


# ==================================================
# CHEMINS DU PROJET
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent

FAQ_PATH = BASE_DIR / "data" / "faq.json"


# ==================================================
# PARAMÈTRES DU CHATBOT
# ==================================================

SEUIL_SIMILARITE = 0.5

MAX_RESULTS = 3


# ==================================================
# MESSAGES DU CHATBOT
# ==================================================

MESSAGE_ACCUEIL = (
    "Bonjour, je suis l'assistant EMC. "
    "Comment puis-je vous aider ?"
)

MESSAGE_INCOMPRIS = (
    "Je n'ai pas bien compris votre question. "
    "Pouvez-vous la reformuler ?"
)

MESSAGE_ERREUR = (
    "Une erreur est survenue. "
    "Veuillez réessayer."
)