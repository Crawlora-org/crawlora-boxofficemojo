import os

from crawlora_boxofficemojo import BoxOfficeMojoClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with BoxOfficeMojoClient(api_key=api_key) as client:
    year_worldwide = client.year_worldwide(year=2024)
    print('year_worldwide', year_worldwide)
    title = client.title(id='tt1630029')
    print('title', title)
