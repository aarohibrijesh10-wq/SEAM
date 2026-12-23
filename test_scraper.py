
# SEAM - Web Scraper Test

from web.scraper import WebScraper


def main():

    scraper = WebScraper()

    prompt = input("\nWhat should SEAM research?\n> ")

    print("\nSEAM: Starting research...")
    print("SEAM: Discovering sources and crawling webpages...\n")

    results = scraper.research(prompt)

    print("\n========== RESEARCH RESULTS ==========\n")

    print("Status:", results["status"])

    if results["status"] == "success":

        print("Research query:", results["query"])
        print("Sources discovered:", results["sources_discovered"])
        print("Pages crawled:", results["pages_crawled"])

        for index, page in enumerate(results["data"], start=1):

            print(f"\n--- PAGE {index} ---")
            print("Title:", page["title"])
            print("URL:", page["url"])
            print("Content:", page["content"][:1000])

    else:

        print("Error:", results["message"])


if __name__ == "__main__":
    main()
