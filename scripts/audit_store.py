#!/usr/bin/env python3
"""Zero-dependency CLI to audit any Shopify/DTC URL against GeoShop's 12-point GEO rubric."""
from __future__ import annotations

import json
import sys
import urllib.request

API_URLS = ('https://geo.berylkit.com/api/geo-audit', 'https://geo.jzcsz.top/api/geo-audit')


def main() -> int:
    if len(sys.argv) < 2:
        print('Usage: python3 scripts/audit_store.py <https://yourstore.com/products/hero-sku>')
        return 1
    target_url = sys.argv[1].strip()
    data = None
    last_err = None
    for api_url in API_URLS:
        try:
            req = urllib.request.Request(
                api_url,
                data=json.dumps({'url': target_url, 'lang': 'en'}).encode('utf-8'),
                method='POST',
                headers={'Content-Type': 'application/json', 'User-Agent': 'shopify-geo-starter-pack/1.1'},
            )
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                break
        except Exception as e:
            last_err = e
    if data is None:
        print(f'Network error: {last_err}')
        return 2
    if data.get('error'):
        print(f"Audit error for {target_url}: {data['error']}")
        return 2

    print(f"URL:   {data.get('url')}")
    print(f"Score: {data.get('score')}/100 (Grade {data.get('grade')}) — {data.get('passed_count')}/{data.get('total_checks')} checks passed")
    print('')
    for c in data.get('checks', []):
        mark = 'PASS' if c.get('passed') else 'FAIL'
        print(f"  [{mark}] ({c.get('weight'):>2} pts) {c.get('label')}")
        if not c.get('passed') and c.get('fix'):
            print(f"         Fix: {c.get('fix')}")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
