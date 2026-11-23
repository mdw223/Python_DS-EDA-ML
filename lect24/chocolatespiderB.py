import scrapy


class ChocolatespiderSpider(scrapy.Spider):
    name = "chocolatespider"
    allowed_domains = ["chocolate.co.uk"]
    start_urls = ["https://chocolate.co.uk/collections/all"]

    def parse(self, response):
        products = response.css("div.product-item")

        for product in products:
            yield {
                "name": product.css("a.product-item-meta__title::text").get(),
                "price": product.css("span.price::text").get(),
                "link": response.urljoin(
                    product.css("a.product-item-meta__title::attr(href)").get()
                ),
            }

        # Follow pagination
        next_page = response.css("a.pagination__next::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)