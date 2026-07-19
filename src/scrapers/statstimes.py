import httpx
from bs4 import BeautifulSoup
from .base import BaseScraper


class StatisticsTimesScraper(BaseScraper):
    source_name = "statisticstimes"
    URL = "https://statisticstimes.com/demographics/countries-by-population.php"

    async def fetch_and_parse(self) -> list[dict]:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

        async with httpx.AsyncClient(headers=headers) as client:
            response = await client.get(self.URL, timeout=15.0)
            response.raise_for_status()

        soup = BeautifulSoup(response.text, 'lxml')
        table = soup.find('table', id='table_id')

        if not table:
            print("❌ Не вдалося знайти таблицю на StatisticsTimes!")
            return []

        data = []
        # Пропускаємо заголовки
        for row in table.find('tbody').find_all('tr'):
            cols = row.find_all('td')

            # На скріншоті 9 колонок. Перевіряємо, чи їх хоча б 8
            if len(cols) >= 8:
                country = cols[0].text.strip()
                population_str = cols[1].text.strip()
                # Беремо останню колонку ([-1]), щоб точно потрапити в Continent
                region = cols[-1].text.strip()

                population = self._clean_population(population_str)

                if population > 0 and country != "World":
                    data.append({
                        "country_name": country,
                        "region_name": region,
                        "population": population,
                        "source": self.source_name
                    })
        return data