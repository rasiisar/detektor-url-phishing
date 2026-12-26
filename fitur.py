import re
from urllib.parse import urlparse


def ekstrak_fitur(url):
    url = str(url).strip()
    if not re.match(r"^[a-zA-Z]+://", url):
        url = "http://" + url
    p = urlparse(url)
    host = p.netloc.split(":")[0]
    kata = ["login", "verify", "update", "secure", "account", "bank"]
    return {
        "panjang_url": len(url),
        "panjang_host": len(host),
        "jumlah_titik": url.count("."),
        "jumlah_strip": url.count("-"),
        "jumlah_digit": sum(c.isdigit() for c in url),
        "ada_at": int("@" in url),
        "ada_ip": int(bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", host))),
        "pakai_https": int(p.scheme == "https"),
        "jumlah_subdomain": max(host.count(".") - 1, 0),
        "jumlah_slash": p.path.count("/"),
        "jumlah_param": url.count("="),
        "ada_kata_curiga": int(any(k in url.lower() for k in kata)),
    }