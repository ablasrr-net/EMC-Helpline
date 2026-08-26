import json
import re
import os

dossier_script = os.path.dirname(os.path.abspath(__file__))
chemin_fichier = os.path.join(dossier_script, "..", "data", "faq.json")

with open(chemin_fichier, "r", encoding="utf-8") as fichier:
    data = json.load(fichier)

dernier_sujet = None

MOTS_SALUTATION = ["bonjour", "salut", "bonsoir", "coucou", "hello", "hey"]

# Mots trop génériques (noms de plateformes, canaux de communication...) pour
# servir de critère de spécificité lors d'une égalité de score : ils
# apparaissent dans plusieurs sujets différents sans indiquer, à eux seuls,
# l'intention réelle de l'utilisateur.
MOTS_PEU_SPECIFIQUES = {
    "instagram", "snapchat", "tiktok", "facebook", "twitter", "whatsapp",
    "internet", "téléphone", "email", "réseaux sociaux", "réseau social",
}

REPONSE_ACCUEIL = (
    "Bonjour, je suis le chatbot de l'EMC (Espace Maroc Cyberconfiance). "
    "Je suis là pour vous informer, vous orienter et vous accompagner si vous "
    "faites face à une situation de cyberviolence (harcèlement en ligne, "
    "diffusion de contenus intimes, menaces, etc.). N'hésitez pas à me "
    "décrire votre situation ou à me poser une question, je suis là pour vous aider."
)

REPONSE_PAR_DEFAUT = (
    "Je suis désolé(e), je n'ai pas d'information précise à ce sujet. "
    "Pouvez-vous reformuler votre question ou me décrire votre situation "
    "autrement ? Vous pouvez aussi contacter directement l'EMC-Helpline : "
    "https://evigilance.ma"
)


def construire_pattern(mot_cle):
    """
    Construit un motif regex tolérant au pluriel simple (ajout d'un 's'),
    mot par mot, pour une expression pouvant contenir plusieurs mots
    (ex: 'message sexuel' -> reconnaît aussi 'messages sexuels').
    """
    mots = mot_cle.lower().split()
    parties = [re.escape(mot) + r"s?" for mot in mots]
    return r'\b' + r'\s+'.join(parties) + r'\b'


def contient_mot_cle(message, mot_cle):
    """Vérifie que mot_cle apparaît comme expression entière (tolérante au pluriel) dans message."""
    pattern = construire_pattern(mot_cle)
    return re.search(pattern, message) is not None


def est_une_salutation(message):
    """Détecte si le message est une simple salutation (premier contact)."""
    return any(contient_mot_cle(message, mot) for mot in MOTS_SALUTATION)


def longueur_specificite(mot):
    """
    Longueur du mot-clé utilisée pour départager les égalités de score.
    Les mots trop génériques (plateformes, canaux...) sont neutralisés
    (longueur 0) pour ne jamais l'emporter face à un mot réellement
    spécifique à l'intention de l'utilisateur.
    """
    if mot.lower() in MOTS_PEU_SPECIFIQUES:
        return 0
    return len(mot)


def trouver_meilleure_entree(message):
    """
    Calcule un score de pertinence pour chaque entrée de la base
    (nombre de mots-clés correspondants). En cas d'égalité, privilégie
    l'entrée dont le mot-clé correspondant est le plus spécifique
    (le plus long, en ignorant les mots trop génériques).
    Renvoie l'entrée gagnante, ou None si rien ne correspond.
    """
    meilleure_entree = None
    meilleur_score = 0
    meilleure_longueur = 0

    for entry in data:
        mots_courte = entry.get("mots_cles_courte", [])
        score = 0
        longueur_max = 0
        for mot in mots_courte:
            if contient_mot_cle(message, mot):
                score += 1
                longueur_max = max(longueur_max, longueur_specificite(mot))

        if score == 0:
            continue

        if (score > meilleur_score) or (score == meilleur_score and longueur_max > meilleure_longueur):
            meilleure_entree = entry
            meilleur_score = score
            meilleure_longueur = longueur_max

    return meilleure_entree


def keyword_matcher(user_input):
    global dernier_sujet
    user_input_lower = user_input.lower()

    # 1. Suivi "en savoir plus" sur le dernier sujet abordé
    mots_detail_generiques = ["en savoir plus", "détails", "détaille", "plus d'informations"]
    if dernier_sujet is not None:
        for mot in mots_detail_generiques:
            if contient_mot_cle(user_input_lower, mot):
                reponse = dernier_sujet.get("reponse_detaillee")
                if reponse:
                    return reponse
                else:
                    return "Je n'ai pas plus de détails à ce sujet."

    # 2. Recherche de l'entrée la plus pertinente (score de correspondance)
    entree = trouver_meilleure_entree(user_input_lower)
    if entree is not None:
        dernier_sujet = entree
        return entree.get("reponse_courte")

    # 3. Cas particulier : simple salutation / premier contact
    if est_une_salutation(user_input_lower):
        dernier_sujet = None
        return REPONSE_ACCUEIL

    # 4. Rien reconnu
    dernier_sujet = None
    return REPONSE_PAR_DEFAUT


if __name__ == "__main__":
    messages_test = [
        ("Qui est l'EMC ?", "EMC"),
        ("en savoir plus", "Détail EMC"),
        ("J'ai été harcelé sur Instagram, comment signaler ?", "Signalement"),
        ("Le cyberharcelement est il puni par la loi ?", "Loi"),
        ("Comment porter plainte pour cyberharcelement ?", "Plainte"),
        ("Mes données personnelles sont elles protégées si je signale ?", "Confidentialité"),
        ("Je me sens tres mal depuis le harcelement", "Mal-être"),
        ("Quelqu'un m'envoie des messages sexuels, c'est grave ?", "Contenu sexuel"),
        ("Bonjour, comment ca va ?", "Accueil"),
        ("Je veux en finir, je n'en peux plus", "Détresse"),

        # 20 tests complémentaires
        ("Un inconnu me demande des photos intimes sur Instagram", "Q14"),
        ("On me fait du chantage à la webcam", "Q14"),
        ("J'ai envoyé une photo nue et maintenant on me menace", "Q14"),
        ("Un adulte se fait passer pour un ado pour me parler", "Q14"),

        ("On se moque de moi au lycée sur Snapchat", "Q13"),
        ("Des élèves de ma classe ont créé un groupe contre moi", "Q13"),
        ("Mon prof m'a humilié sur Facebook", "Q13"),

        ("Comment dénoncer un compte qui me harcèle ?", "Q3"),
        ("Qui contacter si on me menace sur les réseaux ?", "Q3"),

        ("Est-ce que je peux signaler sans donner mon nom ?", "Q8"),
        ("J'ai peur qu'on sache que c'est moi qui ai signalé", "Q8"),

        ("Je dors plus depuis qu'on m'insulte en ligne", "Q10"),
        ("J'ai perdu confiance en moi à cause du harcèlement", "Q10"),

        ("Je veux mourir", "Q20"),
        ("J'ai envie de me faire du mal", "Q20"),
        ("Je n'en peux plus, je vais craquer", "Q20"),

        ("Quel est le numéro de téléphone de l'EMC ?", "Défaut"),
        ("Bonjour", "Accueil"),

        ("Je suis témoin de harcèlement, que faire ?", "Q19"),
        ("Comment aider un ami victime de cyberharcèlement ?", "Q19"),
    ]

    for i, (msg, attendu) in enumerate(messages_test, 1):
        reponse = keyword_matcher(msg)

        print(f"--- Test {i} ---")
        print(f"Message          : {msg}")
        print(f"Réponse attendue : {attendu}")
        print(f"Réponse obtenue  : {reponse}")
        print()
    