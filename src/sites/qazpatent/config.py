from src.core.clients.request.curlcffi.client import CurlCffiClient
from src.core.factories.dto import NewsScrapingConfigDTO, ScrapingConfigsDTO
from src.core.pagination.pagination import PagePagination
from src.core.repositories.django_orm.repositories import ArticleRepository

from .news.parser import NewsParser
from .news.scraper import NewsScraper

SCRAPING_CONFIGS = ScrapingConfigsDTO(
    news=NewsScrapingConfigDTO(
        scraper=NewsScraper,
        parser=NewsParser,
        client=CurlCffiClient,
        repository=ArticleRepository,
        pagination=PagePagination,
    )
)
