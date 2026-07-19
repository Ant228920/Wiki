from abc import ABC, abstractmethod
import re

class BaseScraper(ABC):
    source_name: str

    @abstractmethod
    async def fetch_and_parse(self) -> list[dict]:
        pass

    def _clean_population(self, text: str) -> int:
        clean_text = re.sub(r'[^\d]', '', text)
        return int(clean_text) if clean_text else 0