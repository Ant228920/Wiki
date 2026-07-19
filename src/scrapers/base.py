from abc import ABC, abstractmethod
import re

class BaseScraper(ABC):
    source_name: str

    @abstractmethod
    async def fetch_and_parse(self) -> list[dict]:
        """Завантажує та парсить дані, повертає список словників."""
        pass

    def _clean_population(self, text: str) -> int:
        """Очищає рядок від ком, пробілів та букв і повертає число."""
        clean_text = re.sub(r'[^\d]', '', text)
        return int(clean_text) if clean_text else 0