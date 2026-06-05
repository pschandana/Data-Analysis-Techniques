import requests
from bs4 import BeautifulSoup

def print_secret_message(doc_url):
    """
    Retrieves character coordinate data from a published Google Doc
    and prints the resulting character grid.
    """

    response = requests.get(doc_url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    rows = []
    for table in soup.find_all("table"):
        for tr in table.find_all("tr"):
            cells = [td.get_text(strip=True) for td in tr.find_all(["td", "th"])]
            if len(cells) >= 3:
                rows.append(cells[:3])

    coordinates = []

    for row in rows:
        try:
            x = int(row[0])
            char = row[1]
            y = int(row[2])
            coordinates.append((x, y, char))
        except ValueError:
            # Skip header rows or malformed rows
            continue

    if not coordinates:
        print("No valid coordinate data found.")
        return

    max_x = max(x for x, _, _ in coordinates)
    max_y = max(y for _, y, _ in coordinates)

    grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]

    for x, y, char in coordinates:
        grid[y][x] = char

    for row in grid:
        print("".join(row))


# Example usage:
print_secret_message(
    " https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub")