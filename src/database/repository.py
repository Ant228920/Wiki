from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from src.database.models import Country


class DatabaseRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def save_countries(self, countries_data: list[dict]):
        if not countries_data:
            return

        source = countries_data[0]['source']

        # Видаляємо старі дані цього джерела
        await self.session.execute(
            text("DELETE FROM countries WHERE source = :source"),
            {"source": source}
        )

        # Додаємо нові
        objects = [Country(**data) for data in countries_data]
        self.session.add_all(objects)
        await self.session.commit()

    async def get_aggregated_regions(self, source: str) -> list[dict]:
        query = text("""
                     SELECT DISTINCT region_name,
                                     SUM(population) OVER w as total_population, FIRST_VALUE(country_name) OVER (PARTITION BY region_name ORDER BY population DESC) as max_country, MAX(population) OVER w as max_pop, FIRST_VALUE(country_name) OVER (PARTITION BY region_name ORDER BY population ASC) as min_country, MIN(population) OVER w as min_pop
                     FROM countries
                     WHERE source = :source
                     WINDOW w AS (PARTITION BY region_name)
                     ORDER BY total_population DESC;
                     """)

        result = await self.session.execute(query, {"source": source})

        aggregated_data = []
        for row in result.mappings():
            aggregated_data.append({
                "Регіон": row["region_name"],
                "Загальне населення": row["total_population"],
                "Найбільша країна": f"{row['max_country']} ({row['max_pop']:,})",
                "Найменша країна": f"{row['min_country']} ({row['min_pop']:,})"
            })

        return aggregated_data