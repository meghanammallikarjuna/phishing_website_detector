import re
from urllib.parse import urlparse

def extract_features(url):
    try:
        parsed = urlparse(url)
        domain = parsed.netloc
        path = parsed.path

        if domain == "":
            return None, "invalid"

        url_lower = url.lower()

        features = [
            len(url),
            url.count("."),
            url.count("-"),
            int("https" not in url[:8]),
            int(len(domain) < 7),
            int("login" in url_lower),
            int("verify" in url_lower),
            int("account" in url_lower),
            int("bank" in url_lower),
            int("secure" in url_lower),
            int("signin" in url_lower or "signup" in url_lower),
            int("update" in url_lower),
            int("password" in url_lower),
            int("free" in url_lower),
            int("offer" in url_lower),
            int("claim" in url_lower),
        ]
        return features, "valid"
    except:
        return None, "invalid"
