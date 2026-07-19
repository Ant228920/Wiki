import asyncio
from src.config import DATA_SOURCE
from src.database.connection import AsyncSessionLocal
from src.database.repository import DatabaseRepository


async def main():
    print(f"📊 Формування звіту за джерелом: {DATA_SOURCE}\n")

    async with AsyncSessionLocal() as session:
        repo = DatabaseRepository(session)
        data = await repo.get_aggregated_regions(DATA_SOURCE)

        if not data:
            print(f"❌ Даних для '{DATA_SOURCE}' не знайдено. Спочатку виконайте 'docker-compose up get_data'.")
            return

        for row in data:
            print(f"Назва регіону:\n{row['Регіон']}")
            print(f"Загальне населення регіону:\n{row['Загальне населення']:,}")
            print(f"Назва найбільшої країни в регіоні (за населенням):\n{row['Найбільша країна'].split(' (')[0]}")
            print(f"Населення найбільшої країни в регіоні:\n{row['Найбільша країна'].split('(')[1].replace(')', '')}")
            print(f"Назва найменшої країни в регіоні:\n{row['Найменша країна'].split(' (')[0]}")
            print(f"Населення найменшої країни в регіоні:\n{row['Найменша країна'].split('(')[1].replace(')', '')}")
            print("-" * 40)


if __name__ == "__main__":
    asyncio.run(main())