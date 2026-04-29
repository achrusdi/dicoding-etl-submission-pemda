from utils.extract import scrape_page
from unittest.mock import patch, Mock


@patch("utils.extract.requests.get")
def test_scrape_page(mock_get):
    html = """
    <html>
    <div class="collection-card">
        <h3>Shirt</h3>
        <span class="price">$10</span>
        <p>Rating: 4.5</p>
        <p>3 Colors</p>
        <p>Size: XL</p>
        <p>Gender: Men</p>
    </div>
    </html>
    """

    mock_response = Mock()
    mock_response.text = html
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = scrape_page(1)

    assert len(result) == 1
    assert result[0]["Title"] == "Shirt"
    assert result[0]["Price"] == "$10"
