import asyncio
import httpx
import re

# Add common low level directories to test (dictionaries)

async def check_status(client, url, expected_status=200):
    # Use HEAD instead of GET to avoid downloading response bodies
    response = await client.head(url)
    assert response.status_code == expected_status, f"{url} returned {response.status_code}"
    return response.status_code

async def main():
    # Add URL adding (root level)
    urls = [
        "https://www.youtube.com",
        "https://google.com",
        "https://www.google.com"
    ]
    
    # AsyncClient pools connections automatically
    async with httpx.AsyncClient() as client:
        tasks = [check_status(client, url) for url in urls]
        results = await asyncio.gather(*tasks, return_exceptions=True)
    for url, status in zip(urls, results):
#        if status != 200:
#            status = str(status)
#            status = re.findall(r".* (\d{3})", status)[0] # To get only error code, not necessary, but optional.
        print(f"{url} -> {status}")

asyncio.run(main())
