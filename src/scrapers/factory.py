from .wikipedia import WikipediaScraper
from .statstimes import StatisticsTimesScraper


class ScraperFactory:
    @staticmethod
    def get_scraper(source_name: str):
        scrapers = {
            "wikipedia": WikipediaScraper,
            "statisticstimes": StatisticsTimesScraper
        }

        scraper_class = scrapers.get(source_name)
        if not scraper_class:
            raise ValueError(f"Невідоме джерело даних: {source_name}. Доступні: {list(scrapers.keys())}")

        return scraper_class()