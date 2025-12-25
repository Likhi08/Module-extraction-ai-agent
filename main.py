import json
from crawler.crawler import crawl_docs
from crawler.content_cleaner import clean_text
from extractor.module_extractor import extract_modules


if __name__ == "__main__":
    url = "https://help.instagram.com"
    pages = crawl_docs(url)

    print(f"Total pages crawled: {len(pages)}")

    cleaned_text = ""
    for _, text in pages:
        cleaned_text += clean_text(text) + "\n"

    modules = extract_modules(cleaned_text)

    # Save output to JSON
    with open("output/modules.json", "w", encoding="utf-8") as f:
        json.dump(modules, f, indent=2, ensure_ascii=False)

    print("\nModules saved to output/modules.json")
