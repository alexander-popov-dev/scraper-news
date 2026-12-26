from src.core.abstract.scrapers import BaseScraper
from src.core.dto import RequestDTO, ResponseDTO


class NewsScraper(BaseScraper):
    def run(self, url: str, proxy: str | None = None) -> ResponseDTO:
        headers = {
            "accept": "*/*",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/159.0.0.0 Safari/537.36",
        }
        request_dto = RequestDTO(
            method="GET", headers=headers, url=url, proxy=proxy, timeout=60
        )
        response_dto = self._client.fetch(request_dto=request_dto)

        return response_dto
