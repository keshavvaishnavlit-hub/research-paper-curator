from opensearchpy import OpenSearch

from src.config import get_settings


def make_opensearch_client() -> OpenSearch:
    """Create and return an OpenSearch client instance."""
    settings = get_settings()
    return OpenSearch(
        hosts=[settings.opensearch_host],
        use_ssl=False,
        verify_certs=False,
        timeout=10,
    )