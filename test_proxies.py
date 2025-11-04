import asyncio
import json
from pathlib import Path
from playwright.async_api import async_playwright
from urllib.parse import urlparse
from colorama import Fore, Style, init

async def test_single_proxy(proxy_config: str):
    """
    Tests a single proxy by launching a visible browser and navigating to Google.
    Handles proxy authentication correctly.
    """
    print(f"Testing proxy: {proxy_config}...")
    
    # Parse the proxy URL to separate credentials from the server address
    parsed_url = urlparse(proxy_config)
    
    proxy_server = f"{parsed_url.scheme}://{parsed_url.hostname}:{parsed_url.port}"
    proxy_username = parsed_url.username
    proxy_password = parsed_url.password

    browser = None
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(
                headless=False,
                proxy={
                    "server": proxy_server,
                    "username": proxy_username,
                    "password": proxy_password
                }
            )
            context = await browser.new_context()
            page = await context.new_page()

            print("Navigating to https://www.google.com...")
            # Increased timeout slightly for manual inspection
            await page.goto("https://www.google.com", timeout=20000, wait_until="domcontentloaded")
            
            page_title = await page.title()
            print(f"✅✅✅ PROXY SUCCESSFUL! ✅✅✅")
            print(f"Successfully loaded page. Title: '{page_title}'")
            
            print("Browser will close in 15 seconds.")
            await asyncio.sleep(15)
            
            await browser.close()
            browser = None

    except Exception as e:
        print(f"\n--- PROXY FAILED ---")
        print(f"Error testing proxy {proxy_config}:")
        print(f"{e}")
        print("--------------------------\n")
        # Keep the browser open for a bit for inspection if something went wrong.
        # This is useful for debugging issues like CAPTCHAs or unexpected page content.
        # In an automated environment, you might want to remove or comment this out.
        if browser:
            # await asyncio.sleep(10) # Wait 10 seconds before closing
            # input("The browser window will remain open for inspection. Press Enter to close it...")
            await browser.close()


async def main():
    """
    Main function to load proxies and test them one by one.
    """
    proxies = []
    # --- تعديل: اقرأ من proxies.txt بدلاً من proxies.json ---
    proxy_file_txt = Path('proxies.txt')

    if not proxy_file_txt.is_file():
        print(f"{Fore.RED}Error: {proxy_file_txt} not found.{Style.RESET_ALL}")
        return

    try:
        with open(proxy_file_txt, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f if line.strip() and not line.strip().startswith('#')]
            # افترض أن كل سطر هو رابط بروكسي
            proxies = [{'url': url, 'label': url.split('@')[0]} for url in lines]
    except Exception as e:
        print(f"{Fore.RED}Error reading {proxy_file_txt}: {e}{Style.RESET_ALL}")
        return

    if not proxies:
        print(f"{Fore.YELLOW}No proxies found in {proxy_file_txt}.{Style.RESET_ALL}")
        return

    test_url = 'http://httpbin.org/ip'
    
    print(f"{Fore.CYAN}--- Testing {len(proxies)} Proxies ---{Style.RESET_ALL}")

    for i, proxy_item in enumerate(proxies):
        proxy_url = proxy_item['url']
        print(f"\n--- Testing Proxy {i+1}/{len(proxies)}: {proxy_item['label']} ---")
        await test_single_proxy(proxy_url)


if __name__ == "__main__":
    # --- تعديل: تهيئة Colorama ليعمل بشكل صحيح على Windows ---
    init(autoreset=True)
    asyncio.run(main())
