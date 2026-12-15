import asyncio
import httpx

with open("wordlist.txt") as words: # This wordlist should have lots of common directory names for websites. That is how 'dir' exploration works.
    low_tags = words.read().splitlines()

async def check_status(client, url, expected_status=200):
    # Use HEAD instead of GET to avoid downloading response bodies
    response = await client.head(url)
    assert response.status_code == expected_status, f"{url} returned {response.status_code}"
    return response.status_code

async def main():
    # Add URL adding (root level)
    urls_root = [
        "https://nazirova.com" # My own website, I will be using for testing. Has 'index', 'about', 'blog', 'resume' pages, etc.
    ]
    urls_low = [f"{urls_root[0]}/{tag}" for tag in low_tags]

    # AsyncClient pools connections automatically
    async with httpx.AsyncClient() as client:
        tasks = [check_status(client, url) for url in urls_low]
        results = await asyncio.gather(*tasks, return_exceptions=True)
    
    with open('found200.txt', 'w') as f: # Results are saved in this txt file. You can change the name if necessary, my choice is overexplaining things...
        for url, status in zip(urls_low, results):
            f.write(f"{url} -> {status}\n" if status == 200 else "")

asyncio.run(main())
