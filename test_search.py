from urllib.parse import urlparse, parse_qs, unquote
from urllib import response
from urllib.parse import quote_plus

import scrapy
from scrapy.crawler import CrawlerProcess


class SearchDiagnostic(scrapy.Spider):

    name = "search_diagnostic"

    async def start(self):

        from urllib.parse import quote_plus
        url = (
            "https://www.bing.com/search?q="
            + quote_plus("quantum computing")
        )

        yield scrapy.Request(
            url=url,
            callback=self.parse,
            errback=self.handle_error
        )

    def parse(self, response):

        print("\n========== SEARCH DIAGNOSTIC ==========")
        print("HTTP status:", response.status)
        print("Response URL:", response.url)
        print("Page title:", response.css("title::text").get())

        links = response.css("a[href]::attr(href)").getall()

        print("\n========== EXTRACTED SOURCES ==========")

        seen = set()

        for link in links:

            parsed = urlparse(link)

            if "bing.com/ck/a" in link:

                params = parse_qs(parsed.query)
                encoded_url = params.get("u", [""])[0]

                if encoded_url.startswith("a1"):
                    encoded_url = encoded_url[2:]

                actual_url = unquote(
                    __import__("base64").urlsafe_b64decode(
                        encoded_url + "=" * (-len(encoded_url) % 4)
                    ).decode("utf-8")
                )

                if actual_url.startswith("http") and actual_url not in seen:
                    seen.add(actual_url)
                    print(actual_url)

        print("Total sources:", len(seen))
        print("======================================")
    def handle_error(self, failure):

        print("\nSEARCH REQUEST FAILED:")
        print(failure)


process = CrawlerProcess({
    "LOG_ENABLED": True,
    "ROBOTSTXT_OBEY": False,
})

process.crawl(SearchDiagnostic)
process.start()
