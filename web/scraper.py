
# SEAM - Prompt Driven Web Crawler
# Powered by Scrapy
# No external search APIs

import scrapy
import base64

from urllib.parse import (
    urlparse,
    quote_plus,
    parse_qs,
    unquote
)

from scrapy.crawler import CrawlerProcess


class SEAMResearchSpider(scrapy.Spider):

    name = "seam_research"

    custom_settings = {
        "ROBOTSTXT_OBEY": True,
        "LOG_ENABLED": True,
        "LOG_LEVEL": "INFO",
        "DOWNLOAD_DELAY": 1,
        "CONCURRENT_REQUESTS_PER_DOMAIN": 1,
        "DEPTH_LIMIT": 2,
        "CLOSESPIDER_PAGECOUNT": 30,
        "TELNETCONSOLE_ENABLED": False,
        "MEMUSAGE_ENABLED": False,
    }

    def __init__(self, query, results, discovered_urls, **kwargs):

        super().__init__(**kwargs)

        self.query = query
        self.results = results
        self.discovered_urls = discovered_urls

        self.discovered_domains = set()
        self.visited_urls = set()

        self.max_start_urls = 10

        self.stats = {
            "search_status": None,
            "search_results": 0,
            "crawl_responses": 0,
            "empty_pages": 0,
            "failed_requests": 0
        }

    async def start(self):

        encoded_query = quote_plus(self.query)

        search_url = (
            "https://www.bing.com/search?q="
            + encoded_query
        )

        print("\n====================================")
        print("SEAM: Starting prompt-driven research")
        print("Research prompt:", self.query)
        print("Search URL:", search_url)
        print("====================================\n")

        yield scrapy.Request(
            url=search_url,
            callback=self.parse_search,
            errback=self.handle_error
        )

    def parse_search(self, response):

        print("\nSEAM DEBUG: Search response received")
        print("HTTP status:", response.status)
        print("Response URL:", response.url)

        self.stats["search_status"] = response.status

        links = response.css(
            "a[href]::attr(href)"
        ).getall()

        for link in links:

            if "bing.com/ck/a" not in link:
                continue

            try:

                parsed = urlparse(link)
                params = parse_qs(parsed.query)

                encoded_url = params.get("u", [""])[0]

                if encoded_url.startswith("a1"):
                    encoded_url = encoded_url[2:]

                decoded_url = base64.urlsafe_b64decode(
                    encoded_url + "=" * (-len(encoded_url) % 4)
                ).decode("utf-8")

                actual_url = unquote(decoded_url)

                parsed_url = urlparse(actual_url)

                domain = parsed_url.hostname

                if not (
                    parsed_url.scheme in ("http", "https")
                    and domain
                ):
                    continue

                if domain in {
                    "go.microsoft.com",
                    "bing.com"
                }:
                    continue

                if actual_url in self.discovered_urls:
                    continue

                self.discovered_urls.add(actual_url)
                self.discovered_domains.add(domain)

            except Exception as error:

                self.logger.debug(
                    "Could not decode search result: %s",
                    error
                )

        self.stats["search_results"] = len(
            self.discovered_urls
        )

        start_urls = list(self.discovered_urls)[
            :self.max_start_urls
        ]

        print("\n========== DISCOVERY RESULTS ==========")
        print("Sources discovered:", len(start_urls))

        for url in start_urls:
            print(url)

        print("Domains:", self.discovered_domains)
        print("=======================================\n")

        if not start_urls:

            print("SEAM ERROR: No research sources discovered.")

            return

        for url in start_urls:

            yield scrapy.Request(
                url=url,
                callback=self.parse_page,
                errback=self.handle_error,
                meta={"depth": 0}
            )

    def parse_page(self, response):

        print("\nSEAM DEBUG: Page response received")
        print("HTTP status:", response.status)
        print("URL:", response.url)

        self.stats["crawl_responses"] += 1

        if response.url in self.visited_urls:
            return

        self.visited_urls.add(response.url)

        title = response.css(
            "title::text"
        ).get(default="").strip()

        paragraphs = response.xpath(
            "//p//text()"
        ).getall()

        content = " ".join(
            text.strip()
            for text in paragraphs
            if text.strip()
        )

        if content:

            self.results.append({
                "url": response.url,
                "title": title,
                "content": content
            })

            print("SEAM: Content extracted successfully.")
            print("Title:", title)
            print("Characters:", len(content))

        else:

            self.stats["empty_pages"] += 1

            print("SEAM WARNING: No paragraph content extracted.")

        current_depth = response.meta.get("depth", 0)

        if current_depth >= 2:
            return

        for link in response.css("a::attr(href)").getall():

            absolute_url = response.urljoin(link)

            parsed = urlparse(absolute_url)

            if (
                parsed.scheme in ("http", "https")
                and parsed.hostname in self.discovered_domains
                and absolute_url not in self.visited_urls
            ):

                yield scrapy.Request(
                    url=absolute_url,
                    callback=self.parse_page,
                    errback=self.handle_error,
                    meta={"depth": current_depth + 1}
                )

    def handle_error(self, failure):

        self.stats["failed_requests"] += 1

        print("\nSEAM CRAWLER ERROR")
        print("URL:", failure.request.url)
        print("Reason:", failure.value)
        print("============================\n")


class WebScraper:

    def __init__(self):

        self.max_start_urls = 10
        self.max_pages = 30

    def research(self, prompt):

        discovered_urls = set()
        results = []

        spider_stats = {}

        try:

            process = CrawlerProcess({
                "LOG_ENABLED": True,
                "LOG_LEVEL": "INFO",
                "ROBOTSTXT_OBEY": True,
                "TELNETCONSOLE_ENABLED": False,
                "MEMUSAGE_ENABLED": False,
                "CLOSESPIDER_PAGECOUNT": self.max_pages
            })

            crawler = process.create_crawler(
                SEAMResearchSpider
            )

            def save_stats(spider, reason):

                spider_stats.update(spider.stats)

            crawler.signals.connect(
                save_stats,
                signal=scrapy.signals.spider_closed
            )

            process.crawl(
                crawler,
                query=prompt,
                results=results,
                discovered_urls=discovered_urls
            )

            process.start()

            print("\n========== SEAM CRAWLER SUMMARY ==========")
            print("Sources discovered:", len(discovered_urls))
            print("Pages downloaded:", spider_stats.get(
                "crawl_responses", 0
            ))
            print("Pages extracted:", len(results))
            print("Failed requests:", spider_stats.get(
                "failed_requests", 0
            ))
            print("Empty pages:", spider_stats.get(
                "empty_pages", 0
            ))
            print("==========================================\n")

            if not results:

                return {
                    "status": "error",
                    "message": "No page content was extracted. Check the diagnostic logs.",
                    "query": prompt,
                    "sources_discovered": len(discovered_urls),
                    "pages_crawled": 0,
                    "data": [],
                    "diagnostics": spider_stats
                }

            return {
                "status": "success",
                "message": "Research pages successfully collected.",
                "query": prompt,
                "sources_discovered": len(discovered_urls),
                "pages_crawled": len(results),
                "data": results,
                "diagnostics": spider_stats
            }

        except Exception as error:

            return {
                "status": "error",
                "message": str(error),
                "query": prompt,
                "sources_discovered": len(discovered_urls),
                "pages_crawled": len(results),
                "data": results,
                "diagnostics": spider_stats
            }
