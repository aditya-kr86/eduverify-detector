import requests
from bs4 import BeautifulSoup

class WebScraper:
    @staticmethod
    def extract_article_text(url: str) -> str:
        """Fetches webpage HTML and handles network or blocking exceptions gracefully."""
        headers = {
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        try:
            # Added explicit stream handling and a slightly longer timeout connection window
            response = requests.get(url, headers=headers, timeout=12)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Wipe script, layout style, and nav channels
            for element in soup(["script", "style", "nav", "footer", "header", "aside", "form"]):
                element.decompose()
                
            paragraphs = soup.find_all(['p', 'article'])
            text_content = " ".join([p.get_text().strip() for p in paragraphs if len(p.get_text().strip()) > 20])
            
            if not text_content:
                raise ValueError("The website loaded, but no meaningful news body text could be parsed.")
                
            return text_content
            
        except requests.exceptions.ConnectionError:
            raise RuntimeError(
                "Network Connection Error: Unable to reach the target server. "
                "Please verify your local internet connection, disable active VPNs/proxies, or check if the domain is down."
            )
        except requests.exceptions.Timeout:
            raise RuntimeError("Network Timeout: The target website took too long to respond. Try again later.")
        except requests.exceptions.HTTPError as e:
            raise RuntimeError(f"HTTP Target Error: The website returned a status code of {e.response.status_code}.")
        except Exception as e:
            raise RuntimeError(f"Scraping Engine Failure: {str(e)}")