import httpx
from bs4 import BeautifulSoup
from .base import BaseScraper


class WikipediaScraper(BaseScraper):
    source_name = "wikipedia"
    URL = "https://en.wikipedia.org/w/index.php?title=List_of_countries_by_population_(United_Nations)&oldid=1215058959"

    async def fetch_and_parse(self) -> list[dict]:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

        async with httpx.AsyncClient(headers=headers) as client:
            response = await client.get(self.URL, timeout=15.0)
            response.raise_for_status()

        soup = BeautifulSoup(response.text, 'lxml')
        tables = soup.find_all('table', class_='wikitable')

        main_table = None
        for tbl in tables:
            if len(tbl.find_all('tr')) > 200:
                main_table = tbl
                break

        if not main_table:
            print("❌ Не вдалося знайти головну таблицю країн!")
            return []

        data = []
        for row in main_table.find_all('tr')[1:]:
            cols = row.find_all(['td', 'th'])

            if len(cols) >= 6:
                # ВАЖЛИВО: додаємо .split('(')[0] для очищення від залежних територій
                country = cols[0].text.split('[')[0].split('(')[0].strip()

                # Беремо населення з першої колонки (1) - дані за 2022
                population_str = cols[1].text.strip()

                # Беремо макрорегіон з колонки 4
                region = cols[4].text.strip()

                population = self._clean_population(population_str)

                if population > 0 and country != "World" and country != "Location":
                    data.append({
                        "country_name": country,
                        "region_name": region,
                        "population": population,
                        "source": self.source_name
                    })

        return data