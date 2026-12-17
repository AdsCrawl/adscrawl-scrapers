"""Build pagination links without losing filters, repeated keys or fragments."""
from urllib.parse import parse_qsl, urlencode, urlsplit


def page_url(url: str, page: int, *, key: str = "page") -> str:
    parts = urlsplit(url)
    filters = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if k != key]
    return parts._replace(query=urlencode([*filters, (key, page)])).geturl()
