from pathlib import Path
import streamlit as st
from chatbot.engine import chatbot  # logique principale du chatbot (fichier engine.py)

IMAGE_PATH = Path(__file__).resolve().parent / "assets" / "illustration.png"

# ==========================================
# SESSION STATE
# ==========================================
if "langue" not in st.session_state:
    st.session_state.langue = "Français"

if "page" not in st.session_state:
    st.session_state.page = "home"

if "messages" not in st.session_state:
    st.session_state.messages = []

st.set_page_config(
    page_title="EMC Helpline",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================================
# TEXTES / TRADUCTIONS
# ==========================================
TEXTS = {
    "Français": {
        "title": "Bienvenue sur EMC Helpline",
        "subtitle": "Posez vos questions sur la cyberviolence. Nous sommes là pour vous aider.",
        "welcome": "Bonjour 👋 Je suis votre assistant virtuel EMC Helpline. "
                    "Comment puis-je vous aider aujourd'hui ?",
        "placeholder": "Tapez votre message ici...",
        "nav_home": "💬 Accueil",
        "nav_about": "ℹ️ À propos",
        "nav_resources": "📚 Ressources utiles",
        "nav_safety": "🛡️ Conseils de sécurité",
        "nav_contact": "✉️ Nous contacter",
        "emergency": "📞 Besoin d'aide immédiate ?",
        "privacy": "🔒 Cette conversation est confidentielle et sécurisée.",
        "tagline": "Vous n'êtes pas seul(e)",
        "about_text": "EMC Helpline est un service d'écoute et d'orientation "
                       "pour les personnes confrontées à des situations de cyberviolence "
                       "(harcèlement en ligne, chantage, usurpation d'identité, etc.). "
                       "Notre assistant virtuel vous oriente vers les bonnes ressources ; "
                       "il ne remplace pas un professionnel.",
        "resources_text": "- Numéro d'écoute : (+212) 06 24 40 58 89 (WhatsApp)\n"
                           "- Signaler un contenu abusif sur les plateformes (Facebook, Instagram, TikTok, X)\n"
                           "- Conserver les preuves (captures d'écran, dates, messages) avant tout signalement\n"
                           "- Contacter les autorités locales en cas de danger",
        "safety_text": "- Ne partagez jamais de mots de passe ou de codes de vérification\n"
                        "- Activez la double authentification sur vos comptes\n"
                        "- Bloquez et signalez les comptes qui vous harcèlent\n"
                        "- Limitez la visibilité de vos publications aux personnes de confiance\n"
                        "- Parlez-en à une personne de confiance, vous n'êtes pas seul(e)",
        "contact_text": "Vous pouvez nous joindre :\n"
                         "- WhatsApp : (+212) 06 24 40 58 89\n"
                         "- Ou directement via le chat ci-dessous",
        "contact_links_label": "🔗 Liens utiles :",
        "contact_links": [
            ("Chatbot EMC (version Beta)", "https://emc-chatbot.vercel.app/"),
            ("cyberconfiance.ma", "https://cyberconfiance.ma"),
            ("evigilance.ma", "https://evigilance.ma"),
        ],
        "emergency_text": "⚠️ En cas de danger immédiat, contactez les services d'urgence locaux. "
                           "Pour une aide rapide non urgente, écrivez-nous sur WhatsApp : (+212) 06 24 40 58 89.",
        "error_chatbot": "Une erreur est survenue lors de la génération de la réponse. Veuillez réessayer.",
        "thinking": "Réflexion en cours...",
    },
    "English": {
        "title": "Welcome to EMC Helpline",
        "subtitle": "Ask about cyberviolence. We are here to help you.",
        "welcome": "Hello 👋 I'm your EMC Helpline virtual assistant. "
                    "How can I help you today?",
        "placeholder": "Type your message here...",
        "nav_home": "💬 Home",
        "nav_about": "ℹ️ About",
        "nav_resources": "📚 Useful resources",
        "nav_safety": "🛡️ Safety tips",
        "nav_contact": "✉️ Contact us",
        "emergency": "📞 Need immediate help?",
        "privacy": "🔒 This conversation is confidential and secure.",
        "tagline": "You are not alone",
        "about_text": "EMC Helpline is a listening and referral service for people facing "
                       "cyberviolence (online harassment, blackmail, identity theft, etc.). "
                       "Our virtual assistant guides you toward the right resources; "
                       "it does not replace a professional.",
        "resources_text": "- Helpline: (+212) 06 24 40 58 89 (WhatsApp)\n"
                           "- Report abusive content on platforms (Facebook, Instagram, TikTok, X)\n"
                           "- Keep evidence (screenshots, dates, messages) before reporting\n"
                           "- Contact local authorities if you are in danger",
        "safety_text": "- Never share passwords or verification codes\n"
                        "- Enable two-factor authentication on your accounts\n"
                        "- Block and report accounts that harass you\n"
                        "- Limit who can see your posts to trusted people\n"
                        "- Talk to someone you trust, you are not alone",
        "contact_text": "You can reach us:\n"
                         "- WhatsApp: (+212) 06 24 40 58 89\n"
                         "- Or directly through the chat below",
        "contact_links_label": "🔗 Useful links:",
        "contact_links": [
            ("EMC Chatbot (Beta version)", "https://emc-chatbot.vercel.app/"),
            ("cyberconfiance.ma", "https://cyberconfiance.ma"),
            ("evigilance.ma", "https://evigilance.ma"),
        ],
        "emergency_text": "⚠️ If you are in immediate danger, contact your local emergency services. "
                           "For quick, non-urgent help, message us on WhatsApp: (+212) 06 24 40 58 89.",
        "error_chatbot": "Something went wrong while generating the response. Please try again.",
        "thinking": "Thinking...",
    },
    "العربية": {
        "title": "مرحبًا بكم في خدمة EMC Helpline",
        "subtitle": "اطرح أسئلتك حول العنف الإلكتروني. نحن هنا لمساعدتك.",
        "welcome": "مرحباً 👋 أنا مساعدك الافتراضي في EMC Helpline. كيف يمكنني مساعدتك اليوم؟",
        "placeholder": "اكتب رسالتك هنا...",
        "nav_home": "💬 الرئيسية",
        "nav_about": "ℹ️ حول",
        "nav_resources": "📚 موارد مفيدة",
        "nav_safety": "🛡️ نصائح الأمان",
        "nav_contact": "✉️ اتصل بنا",
        "emergency": "📞 هل تحتاج إلى مساعدة فورية؟",
        "privacy": "🔒 هذه المحادثة سرية وآمنة.",
        "tagline": "أنت لست وحدك",
        "about_text": "خدمة EMC Helpline هي خدمة استماع وتوجيه للأشخاص الذين يواجهون العنف "
                       "الإلكتروني (التحرش عبر الإنترنت، الابتزاز، انتحال الهوية...). "
                       "مساعدنا الافتراضي يوجهكم نحو الموارد المناسبة ولا يغني عن مختص.",
        "resources_text": "- رقم الاستماع: (+212) 06 24 40 58 89 (واتساب)\n"
                           "- الإبلاغ عن المحتوى المسيء على المنصات (فيسبوك، إنستغرام، تيك توك، إكس)\n"
                           "- احتفظ بالأدلة (لقطات شاشة، تواريخ، رسائل) قبل الإبلاغ\n"
                           "- تواصل مع السلطات المحلية في حال وجود خطر",
        "safety_text": "- لا تشارك أبدًا كلمات المرور أو رموز التحقق\n"
                        "- فعّل المصادقة الثنائية على حساباتك\n"
                        "- احظر وأبلغ عن الحسابات التي تضايقك\n"
                        "- قيّد من يمكنه رؤية منشوراتك\n"
                        "- تحدث إلى شخص تثق به، أنت لست وحدك",
        "contact_text": "يمكنكم التواصل معنا:\n"
                         "- واتساب: (+212) 06 24 40 58 89\n"
                         "- أو مباشرة عبر المحادثة أدناه",
        "contact_links_label": "🔗 روابط مفيدة:",
        "contact_links": [
            ("Chatbot EMC (نسخة تجريبية)", "https://emc-chatbot.vercel.app/"),
            ("cyberconfiance.ma", "https://cyberconfiance.ma"),
            ("evigilance.ma", "https://evigilance.ma"),
        ],
        "emergency_text": "⚠️ في حال وجود خطر فوري، تواصل مع خدمات الطوارئ المحلية. "
                           "للحصول على مساعدة سريعة غير طارئة، راسلنا على واتساب: (+212) 06 24 40 58 89.",
        "error_chatbot": "حدث خطأ أثناء توليد الرد. يرجى المحاولة مرة أخرى.",
        "thinking": "جارٍ التفكير...",
    },
}

RTL_LANGS = {"العربية"}

# ------------------------------------------
# Phrases suggérées par page (quick replies)
# ------------------------------------------
SUGGESTIONS = {
    "Français": {
        "home": [
            "Je suis victime de harcèlement en ligne",
            "On menace de diffuser mes photos",
            "Comment protéger mon compte ?",
        ],
        "about": [
            "Qu'est-ce que la cyberviolence ?",
            "Comment fonctionne ce service ?",
            "Mes échanges sont-ils confidentiels ?",
        ],
        "resources": [
            "Comment signaler un contenu abusif ?",
            "Comment porter plainte pour cyberviolence ?",
            "Vers qui puis-je être orienté(e) ?",
        ],
        "safety": [
            "Comment protéger mes comptes en ligne ?",
            "Comment bloquer une personne qui me harcèle ?",
            "Que faire si on me fait du chantage ?",
        ],
        "contact": [
            "Comment vous contacter directement ?",
            "Puis-je rester anonyme ?",
        ],
        "emergency": [
            "J'ai besoin d'aide maintenant",
            "Je me sens en danger, que faire ?",
        ],
    },
    "English": {
        "home": [
            "I'm being harassed online",
            "Someone is threatening to leak my photos",
            "How do I protect my account?",
        ],
        "about": [
            "What is cyberviolence?",
            "How does this service work?",
            "Is my conversation confidential?",
        ],
        "resources": [
            "How do I report abusive content?",
            "How do I file a complaint?",
            "Who can I be referred to?",
        ],
        "safety": [
            "How do I protect my online accounts?",
            "How do I block someone harassing me?",
            "What do I do if I'm being blackmailed?",
        ],
        "contact": [
            "How can I contact you directly?",
            "Can I stay anonymous?",
        ],
        "emergency": [
            "I need help right now",
            "I feel unsafe, what should I do?",
        ],
    },
    "العربية": {
        "home": [
            "أتعرض للتحرش عبر الإنترنت",
            "يهددونني بنشر صوري",
            "كيف أحمي حسابي؟",
        ],
        "about": [
            "ما هو العنف الإلكتروني؟",
            "كيف تعمل هذه الخدمة؟",
            "هل محادثتي سرية؟",
        ],
        "resources": [
            "كيف أبلغ عن محتوى مسيء؟",
            "كيف أقدم شكوى؟",
            "إلى من يمكن توجيهي؟",
        ],
        "safety": [
            "كيف أحمي حساباتي عبر الإنترنت؟",
            "كيف أحظر شخصًا يضايقني؟",
            "ماذا أفعل إذا تعرضت للابتزاز؟",
        ],
        "contact": [
            "كيف أتواصل معكم مباشرة؟",
            "هل يمكنني البقاء مجهول الهوية؟",
        ],
        "emergency": [
            "أحتاج إلى مساعدة الآن",
            "أشعر أنني في خطر، ماذا أفعل؟",
        ],
    },
}

# ==========================================
# SIDEBAR (navigation uniquement)
# ==========================================
with st.sidebar:
    st.markdown(
        """<h2 style="font-size: 24px; font-weight: 700; color: #5B2DBD;">EMC Helpline🚻</h2>""",
        unsafe_allow_html=True,
    )

    langue = st.selectbox(
        "Langue / اللغة / Language",
        list(TEXTS.keys()),
        index=list(TEXTS.keys()).index(st.session_state.langue),
        label_visibility="collapsed",
    )
    st.session_state.langue = langue
    t = TEXTS[st.session_state.langue]

    nav_items = [
        ("home", t["nav_home"]),
        ("about", t["nav_about"]),
        ("resources", t["nav_resources"]),
        ("safety", t["nav_safety"]),
        ("contact", t["nav_contact"]),
        ("emergency", t["emergency"]),
    ]
    for page_key, label in nav_items:
        if st.button(label, use_container_width=True, key=f"nav_{page_key}"):
            st.session_state.page = page_key

    st.markdown("---")
    st.caption(t["privacy"])

st.markdown(
    """
    <style>
    [data-testid="stSidebar"] .stButton>button {
        width: 100%;
        height: 55px;
        font-size: 16px;
        font-weight: bold;
        color: white;
        background-color: #5B2DBD;
        border: none;
        border-radius: 5px;
        cursor: pointer;
    }
    [data-testid="stSidebar"] .stButton>button:hover {
        background-color: #4A1A9C;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

t = TEXTS[st.session_state.langue]
text_align = "right" if st.session_state.langue in RTL_LANGS else "left"
direction = "rtl" if st.session_state.langue in RTL_LANGS else "ltr"

# ==========================================
# TITRE PRINCIPAL + ILLUSTRATION
# ==========================================
col1, col2 = st.columns([3, 1])

with col1:
    st.markdown(
        f"""<h1 style="font-size: 42px; color: #4B2DBD; margin-bottom: 10px;
        text-align:{text_align}; direction:{direction};">{t['title']} 👋</h1>""",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""<p style="font-size: 20px; color: #333333; text-align:{text_align};
        direction:{direction};">{t['subtitle']}</p>""",
        unsafe_allow_html=True,
    )

with col2:
    if IMAGE_PATH.exists():
        st.image(str(IMAGE_PATH), width=220)
    else:
        st.error(f"Image not found: {IMAGE_PATH}")

# ==========================================
# CONTENU SPÉCIFIQUE À LA PAGE SÉLECTIONNÉE
# ==========================================
page_body = {
    "about": t["about_text"],
    "resources": t["resources_text"],
    "safety": t["safety_text"],
    "contact": t["contact_text"],
    "emergency": t["emergency_text"],
}

if st.session_state.page in page_body:
    st.markdown(
        f"""<div style="background-color:#F5F0FF; padding:20px; border-radius:10px;
        margin-bottom:20px; text-align:{text_align}; direction:{direction};
        white-space:pre-line;">{page_body[st.session_state.page]}</div>""",
        unsafe_allow_html=True,
    )

    # Liens utiles supplémentaires sur la page "Nous contacter"
    if st.session_state.page == "contact" and t.get("contact_links"):
        links_html = "".join(
            f"""<li style="margin-bottom:6px;">
                <a href="{url}" target="_blank" style="color:#5B2DBD; font-weight:600;
                text-decoration:none;">{label}</a>
            </li>"""
            for label, url in t["contact_links"]
        )
        st.markdown(
            f"""<div style="background-color:#F5F0FF; padding:20px; border-radius:10px;
            margin-top:-10px; margin-bottom:20px; text-align:{text_align}; direction:{direction};">
            <p style="font-weight:700; color:#4B2DBD; margin-bottom:8px;">{t["contact_links_label"]}</p>
            <ul style="margin:0; padding-{'right' if direction == 'rtl' else 'left'}:20px;">
                {links_html}
            </ul>
            </div>""",
            unsafe_allow_html=True,
        )

# ==========================================
# MESSAGE DE BIENVENUE (uniquement sur la page d'accueil)
# ==========================================
if st.session_state.page == "home" and not st.session_state.messages:
    st.markdown(
        f"""<p style="font-size: 18px; text-align:{text_align}; direction:{direction};">
        {t['welcome']}</p>""",
        unsafe_allow_html=True,
    )

# ==========================================
# PHRASES SUGGÉRÉES (quick replies) POUR LA PAGE COURANTE
# ==========================================
clicked_suggestion = None
suggestions = SUGGESTIONS.get(st.session_state.langue, {}).get(st.session_state.page, [])

if suggestions:
    st.markdown(
        f"""<p style="font-size:14px; color:#5B2DBD; font-weight:600;
        text-align:{text_align}; direction:{direction}; margin-top:10px;">
        {"💡 Questions fréquentes :" if st.session_state.langue != "English" else "💡 Common questions:"}
        </p>""",
        unsafe_allow_html=True,
    )
    chip_cols = st.columns(len(suggestions))
    for col, phrase in zip(chip_cols, suggestions):
        with col:
            if st.button(phrase, key=f"sugg_{st.session_state.page}_{phrase}", use_container_width=True):
                clicked_suggestion = phrase

# ==========================================
# CHAT (toujours accessible, quelle que soit la page)
# ==========================================
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_message = st.chat_input(t["placeholder"]) or clicked_suggestion

if user_message:
    st.session_state.messages.append({"role": "user", "content": user_message})

    with st.chat_message("user"):
        st.markdown(user_message)

    with st.chat_message("assistant"):
        with st.spinner(t["thinking"]):
            try:
                reponse = chatbot(user_message)
            except Exception as exc:
                reponse = t["error_chatbot"]
                st.caption(f"(debug: {exc})")
        st.markdown(reponse)

    st.session_state.messages.append({"role": "assistant", "content": reponse})