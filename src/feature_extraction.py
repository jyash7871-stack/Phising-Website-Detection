from urllib.parse import urlparse
import ipaddress


def extract_features(url):

    # Parse the URL
    parsed_url = urlparse(url)

    # Extract domain
    domain = parsed_url.hostname or ""

    # Feature 1: Total URL length
    url_length = len(url)

    # Feature 2: Is HTTPS being used?
    uses_https = 1 if parsed_url.scheme.lower() == "https" else 0

    # Feature 3: Does the URL contain an IP address?
    try:
        ipaddress.ip_address(domain)
        has_ip_address = 1
    except ValueError:
        has_ip_address = 0

    # Feature 4: Number of dots in the domain
    number_of_dots = domain.count(".")

    # Feature 5: Does the domain contain a hyphen?
    has_hyphen = 1 if "-" in domain else 0

    # Feature 6: Does the URL contain an @ symbol?
    has_at_symbol = 1 if "@" in url else 0

    # Feature 7: Count suspicious keywords
    suspicious_words = [
        "login", "verify", "account",
        "update", "secure", "bank",
        "password", "signin"
    ]

    keyword_count = sum(
        word in url.lower() for word in suspicious_words
    )

    # Feature 8: Number of URL parameters
    parameter_count = parsed_url.query.count("=")

    # Store all extracted features
    features = {
        "url_length": url_length,
        "uses_https": uses_https,
        "has_ip_address": has_ip_address,
        "number_of_dots": number_of_dots,
        "has_hyphen": has_hyphen,
        "has_at_symbol": has_at_symbol,
        "keyword_count": keyword_count,
        "parameter_count": parameter_count
    }

    return features


# Test our function
if __name__ == "__main__":

    test_url = "https://example.com/login?user=123"

    result = extract_features(test_url)

    print("URL:", test_url)
    print("\nExtracted Features:")

    for feature, value in result.items():
        print(f"{feature}: {value}")