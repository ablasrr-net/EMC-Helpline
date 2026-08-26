
"""
Moteur principal du chatbot EMC.

Ce fichier constitue le point d'entrée du moteur de conversation.
Il ne réalise pas directement la recherche par mots-clés :
cette tâche est confiée à keyword_matcher.py.

Responsabilités de ce fichier :
- recevoir le message de l'utilisateur ;
- vérifier que le message est valide ;
- transmettre le message au keyword_matcher ;
- retourner la réponse du chatbot ;
- fournir une interface simple pour app.py et les tests.
"""
import os
dossier_script = os.path.dirname(os.path.abspath(__file__))
chemin_fichier = os.path.join(dossier_script, "..", "chatbot", "keyword_matcher.py")

try:
    from .keyword_matcher import keyword_matcher
except ImportError:
    from keyword_matcher import keyword_matcher


def traiter_message(message):
    """
    Traite un message utilisateur et retourne la réponse du chatbot.

    Parameters
    ----------
    message : str
        Message envoyé par l'utilisateur.

    Returns
    -------
    str
        Réponse générée par le moteur.
    """

    # Vérification du type du message
    if not isinstance(message, str):
        return "Veuillez saisir votre question sous forme de texte."

    # Suppression des espaces inutiles
    message = message.strip()

    # Gestion d'un message vide
    if not message:
        return "Veuillez saisir une question."

    # Transmission au moteur de recherche par mots-clés
    reponse = keyword_matcher(message)

    return reponse


def chatbot(message):
    """
    Fonction principale du chatbot.

    Cette fonction constitue l'interface utilisée par l'application
    Streamlit et par les tests.

    Parameters
    ----------
    message : str
        Question ou message de l'utilisateur.

    Returns
    -------
    str
        Réponse du chatbot.
    """

    return traiter_message(message)


if __name__ == "__main__":
    # Tests rapides du moteur
    messages_test = [
        "Bonjour",
        "Qu'est-ce que le cyberharcèlement ?",
        "Comment porter plainte pour cyberharcèlement ?",
        "Comment signaler un compte qui me harcèle ?",
        "En savoir plus",
        "",
    ]

    for message in messages_test:
        print("=" * 60)
        print(f"Utilisateur : {message}")

        reponse = chatbot(message)

        print(f"Chatbot     : {reponse}")
