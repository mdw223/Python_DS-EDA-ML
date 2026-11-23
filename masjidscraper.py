import scrapy

# Run: scrapy runspider masjidscraper.py -o prayer-times.json

class MasjidscraperSpider(scrapy.Spider):
    name = "masjidscraper"
    allowed_domains = ["raleighmasjid.org"]
    start_urls = ["https://raleighmasjid.org"]

    def parse(self, response):
        for day in response.css("div.prayertimes-day"):
            headers = day.css(
                "div.prayertimes-day-titles "
                "div.prayertimes-day-title::text"
            ).getall()

            prayer_times = []

            for row in day.css("div.prayertimes-day-infos"):
                values = row.css(
                    "div.prayertimes-day-info::text"
                ).getall()

                if values:
                    prayer_times.append(dict(
                        zip(
                            [header.strip() for header in headers],
                            [value.strip() for value in values],
                        )
                    ))

            yield {
                "day": day.css(
                    "div.prayertimes-day-main::text"
                ).get(default="").strip(),
                "prayer_times": prayer_times,
            }