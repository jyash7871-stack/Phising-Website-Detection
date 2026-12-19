from urllib.parse import urlparse
import ipaddress
import re


def extract_features_v2(url):

    url = str(url).strip()

    # Add a scheme if the user doesn't provide one
    if "://" not in url:
        url = "https://" + url

    parsed = urlparse(url)

    domain = parsed.hostname or ""

    # Extract domain information
    try:
        ipaddress.ip_address(domain)
        is_ip = 1
    except ValueError:
        is_ip = 0

    domain_parts = domain.split(".")

    # Count characters
    letters = sum(c.isalpha() for c in url)
    digits = sum(c.isdigit() for c in url)

    special_chars = sum(
        not c.isalnum() for c in url
    )

    # Detect basic obfuscation indicators
    obfuscated_chars = sum(
        url.lower().count(code)
        for code in ["%3a", "%2f", "%40", "%2e"]
    )

    # Extract URL features
    features = {
        "URLLength": len(url),
        "DomainLength": len(domain),
        "IsDomainIP": is_ip,
        "TLDLength": len(domain_parts[-1]) if domain_parts else 0,
        "NoOfSubDomain": max(0, len(domain_parts) - 2),
        "HasObfuscation": int(obfuscated_chars > 0),
        "NoOfObfuscatedChar": obfuscated_chars,
        "ObfuscationRatio": obfuscated_chars / max(1, len(url)),
        "NoOfLettersInURL": letters,
        "LetterRatioInURL": letters / max(1, len(url)),
        "NoOfDegitsInURL": digits,
        "DegitRatioInURL": digits / max(1, len(url)),
        "NoOfEqualsInURL": url.count("="),
        "NoOfQMarkInURL": url.count("?"),
        "NoOfAmpersandInURL": url.count("&"),
        "NoOfOtherSpecialCharsInURL": special_chars,
        "SpacialCharRatioInURL": special_chars / max(1, len(url)),
        "IsHTTPS": int(parsed.scheme.lower() == "https")
    }

    return features


if __name__ == "__main__":

    test_url = "https://google.com"

    print("Testing URL:", test_url)
    print("\nExtracted Features:")

    for name, value in extract_features_v2(test_url).items():
        print(f"{name}: {value}")