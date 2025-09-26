import pytest

from playwright_scraper.scraper import fetch_title


@pytest.mark.asyncio
async def test_fetch_title_example():
    title = await fetch_title("https://example.com")
    assert "Example Domain" in title
