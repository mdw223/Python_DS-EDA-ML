import scrapy

# Run: scrapy runspider calendarscraper.py -a year=2026 -a month=12 -o december-calendar.json

class CalendarscraperSpider(scrapy.Spider):
    name = "calendarscraper"
    allowed_domains = ["raleighmasjid.org"]

    def __init__(self, year="2026", month="11", *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.year = int(year)
        self.month = int(month)
        self.start_urls = [
            "https://raleighmasjid.org/API/prayer/month/"
            f"?year={self.year}&month={self.month}"
        ]

    def parse(self, response):
        for date, times in response.json().items():
            hijri = times["hijri"]

            yield {
                "date": date,
                "hijri": (
                    f'{hijri["day"]} {hijri["month"]} '
                    f'{hijri["year"]}'
                ),
                "adhan": times["adhan"],
                "iqamah": times["iqamah"],
            }