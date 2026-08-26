import unicodedata
def normalize(text):
    """
    Normalize the input text by converting it to lowercase and removing leading/trailing whitespace.

    Args:
        text (str): The input text to normalize.

    Returns:
        str: The normalized text.
    """
    if not isinstance(text, str):
        raise ValueError("Input must be a string.")
    
    return text.strip().lower()
def remove_punctuation(text):
    """
    Remove punctuation from the input text.

    Args:
        text (str): The input text from which to remove punctuation.

    Returns:
        str: The text without punctuation.
    """
    if not isinstance(text, str):
        raise ValueError("Input must be a string.")
    import string
    translator = str.maketrans(string.punctuation, " " * len(string.punctuation))
    return text.translate(translator)
def tokenize(text):
    """
    Tokenize the input text into a list of words.

    Args:
        text (str): The input text to tokenize.

    Returns:
        list: A list of words extracted from the text.
    """
    if not isinstance(text, str):
        raise ValueError("Input must be a string.")
    
    return text.split()

def remove_accents(text):
    """Supprime les accents du texte (é -> e, à -> a, etc.)."""
    if not isinstance(text, str):
        raise ValueError("Input must be a string.")
    nfkd = unicodedata.normalize("NFD", text)
    return "".join(c for c in nfkd if unicodedata.category(c) != "Mn")
def clean_text(text):
    text = normalize(text)
    text = remove_accents(text)
    text = remove_punctuation(text)
    return tokenize(text)