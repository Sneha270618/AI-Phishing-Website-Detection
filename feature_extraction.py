import re
from urllib.parse import urlparse

def extract_features(url):

    features = []

    url = url.strip().lower()

    if not url.startswith(("http://", "https://")):
        url = "http://" + url

    parsed = urlparse(url)

    domain = parsed.hostname or ""
    path = parsed.path
    query = parsed.query

    # 1. Basic URL features
    features.append(len(url))
    features.append(len(domain))
    features.append(len(path))
    features.append(url.count('.'))
    features.append(url.count('-'))
    features.append(url.count('@'))
    features.append(url.count('//'))
    features.append(url.count('?'))
    features.append(url.count('='))
    features.append(url.count('_'))

    # 2. Security features
    features.append(1 if parsed.scheme == 'https' else 0)
    features.append(1 if re.search(r'\d+\.\d+\.\d+\.\d+', domain) else 0)

    # 3. Suspicious words
    suspicious_words = [
        'login', 'verify', 'secure', 'account',
        'update', 'bank', 'password', 'signin',
        'confirm', 'wallet', 'payment'
    ]

    features.append(
        sum(1 for word in suspicious_words if word in url)
    )

    # 4. Domain characteristics
    features.append(len(domain.split('.')[0]) if domain else 0)
    features.append(1 if re.search(r'\d', domain) else 0)
    features.append(max(len(domain.split('.')) - 2, 0))

    # 5. Additional URL features
    features.append(path.count('/'))
    features.append(len(query))
    features.append(1 if parsed.fragment else 0)
    features.append(1 if parsed.port else 0)
    features.append(1 if 'www.' in domain else 0)
    features.append(1 if 'xn--' in domain else 0)
    features.append(url.count('%'))

    # 6. URL shortening services
    shorteners = [
        'bit.ly', 'tinyurl.com', 't.co',
        'goo.gl', 'ow.ly', 'is.gd'
    ]

    features.append(
        1 if any(site in domain for site in shorteners) else 0
    )

    return features