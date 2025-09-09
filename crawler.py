import scrapy
from scrapy.crawler import CrawlerProcess

class ProductSpider(scrapy.Spider):
    name = "products"
    start_urls = [
        "https://www.flipkart.com/search?q=soap"  # Example search
    ]

    def parse(self, response):
        for product in response.css('div._1AtVbE'):
            title = product.css('a.s1Q9rs::text').get()
            image = product.css('img._396cs4::attr(src)').get()
            if title and image:
                yield {"title": title, "image": response.urljoin(image)}

def run_crawler():
    process = CrawlerProcess(settings={"LOG_LEVEL": "ERROR"})
    process.crawl(ProductSpider)
    process.start()
