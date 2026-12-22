import re
import logging

logger = logging.getLogger(__name__)

# Prohibited words
BLACKLIST = {
    "damn",
    "hell",
    "idiot",
    "stupid",
    "fool"
}

SAFE_FALLBACK = "[Content removed for safety]"


def check_safety(text: str) -> bool:
    """
    Returns True if the text is safe.
    Returns False if prohibited content is detected.
    """

    if not isinstance(text, str) or not text.strip():
        return False

    # Check prohibited words
    words = re.findall(r"\b\w+\b", text.lower())

    for word in words:
        if word in BLACKLIST:
            logger.warning("Safety filter blocked prohibited language.")
            return False

    # Check email addresses
    email_pattern = r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"

    if re.search(email_pattern, text):
        logger.warning("Safety filter blocked possible personal information.")
        return False

    # Check phone numbers
    phone_pattern = r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)"

    if re.search(phone_pattern, text):
        logger.warning("Safety filter blocked possible personal information.")
        return False

    return True