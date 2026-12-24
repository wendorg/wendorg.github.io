"""Use the existing application without duplicating JSON, cookies or redirects."""
from pathlib import Path

page = Path('source.html').read_text()
for token in ('id="brief"', 'google-adsense-account', 'accuracy.html', 'services.html', '取得</summary>', 'const stations=['):
    if token not in page:
        raise ValueError('Incomplete application page: '+token)
if 'adsbygoogle.js' in page:
    raise ValueError('No ad loader on the application')
page = page.replace('<meta charset="utf-8">', '<meta charset="utf-8"><base href="/weather_site_compare/">', 1)
Path('public/index.html').write_text(page)
