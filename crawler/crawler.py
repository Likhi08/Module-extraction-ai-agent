import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


def crawl_docs(start_url, max_pages=20):
    """
    Crawl documentation pages starting from a given URL.
    Returns a list of (url, extracted_text).
    """

    visited = set()
    queue = [start_url]
    pages = []

    base_domain = urlparse(start_url).netloc

    while queue and len(pages) < max_pages:
        current_url = queue.pop(0)

        if current_url in visited:
            continue

        try:
            response = requests.get(current_url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            # Extract visible text only
            text = soup.get_text(separator="\n", strip=True)

            pages.append((current_url, text))
            visited.add(current_url)

            # Collect internal links
            for link in soup.find_all("a", href=True):
                href = link["href"]
                full_url = urljoin(current_url, href)

                if (
                    urlparse(full_url).netloc == base_domain
                    and full_url not in visited
                    and full_url not in queue
                ):
                    queue.append(full_url)

        except Exception as e:
            print(f"Failed to crawl {current_url}: {e}")

    return pages
