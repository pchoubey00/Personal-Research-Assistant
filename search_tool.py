from ddgs import DDGS
from urllib.parse import urlparse
from pprint import pprint

BAD_DOMAINS = {
    "yahoo.com",
    "mail.yahoo.com",
}

BAD_KEYWORDS = {
    "login",
    "sign in",
    "homepage",
}

def normalize_domain(url: str) -> str:
    return urlparse(url).netloc.lower().replace("www.", "")

def search_web(topic: str, max_results: int = 12) -> list[dict]:
    results = []
    domain_counts = {}

    try:
        with DDGS() as ddgs:
            raw_results = list(ddgs.text(topic, max_results=max_results))
    except Exception as e:
        print(f"Search error: {e}")
        return []

    print("RAW RESULTS:")
    pprint(raw_results)

    for r in raw_results:
        url = r.get("href") or r.get("url") or ""
        title = (r.get("title") or "").strip()
        snippet = (r.get("body") or r.get("snippet") or "").strip()

        if not url:
            continue

        domain = normalize_domain(url)
        if not domain:
            continue

        if domain in BAD_DOMAINS:
            continue

        lower_title = title.lower()
        if any(bad in lower_title for bad in BAD_KEYWORDS):
            continue

        if domain_counts.get(domain, 0) >= 2:
            continue

        results.append({
            "title": title,
            "url": url,
            "snippet": snippet
        })
        domain_counts[domain] = domain_counts.get(domain, 0) + 1

        if len(results) >= 5:
            break

    print("FINAL RESULTS:")
    pprint(results)
    return results