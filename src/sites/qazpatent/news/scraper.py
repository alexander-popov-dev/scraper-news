from src.core.abstract.scrapers import BaseScraper
from src.core.dto import RequestDTO, ResponseDTO


class NewsScraper(BaseScraper):
    def run(self, url: str, proxy: str | None = None) -> ResponseDTO:
        headers = {
            "accept": "*/*",
        }
        request_dto = RequestDTO(
            method="GET", headers=headers, url=url, proxy=proxy, verify=False
        )
        response_dto = self._client.fetch(request_dto=request_dto)

        return response_dto
