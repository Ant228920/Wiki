import asyncio
from src.config import DATA_SOURCE
from src.database.connection import init_db, AsyncSessionLocal
from src.database.repository import DatabaseRepository
from src.scrapers.factory import ScraperFactory


async def main():
    print("⏳ Ініціалізація бази даних...")
    await init_db()

    print(f"🌍 Вибране джерело даних: {DATA_SOURCE}")
    scraper = ScraperFactory.get_scraper(DATA_SOURCE)

    print("⏳ Завантаження та парсинг даних (це може зайняти кілька секунд)...")
    try:
        countries_data = await scraper.fetch_and_parse()
        print(f"✅ Успішно спарсено {len(countries_data)} країн.")
    except Exception as e:
        print(f"❌ Помилка при парсингу: {e}")
        return

    print("⏳ Збереження в базу даних...")
    async with AsyncSessionLocal() as session:
        repo = DatabaseRepository(session)
        await repo.save_countries(countries_data)

    print("🎉 Дані успішно збережено!")


if __name__ == "__main__":
    asyncio.run(main())