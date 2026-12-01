import aiohttp

async def fetch_latest_vulnerabilities():
    """
    Asynchronously fetches recent vulnerabilities from the public GitHub Advisories API.
    Returns a list of dictionaries with basic vulnerability info.
    """
    url = "https://api.github.com/advisories"
    
    # Headers required by the GitHub API
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "Vuln-Monitor-Bot"
    }

    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url, headers=headers, timeout=10) as response:
                if response.status != 200:
                    print(f"API Error: status code {response.status}")
                    return []
                
                data = await response.json()
                vulnerabilities = []

                # Iterate through vulnerabilities and extract necessary fields
                for item in data:
                    cve_id = item.get("cve_id")
                    if not cve_id:
                        continue  # Skip if there is no CVE ID
                    
                    summary = item.get("summary", "No description available")
                    html_url = item.get("html_url", "https://github.com/advisories")
                    
                    # Extract and safely convert CVSS score if available
                    cvss_data = item.get("cvss")
                    if cvss_data and isinstance(cvss_data, dict):
                        raw_score = cvss_data.get("score")
                        cvss_score = float(raw_score) if raw_score is not None else 0.0
                    else:
                        cvss_score = 0.0

                    # Extract affected product/package name
                    affected = item.get("affected", [])
                    product = affected[0].get("package", {}).get("name", "unknown") if affected else "unknown"

                    vulnerabilities.append({
                        "cve_id": cve_id,
                        "product": product,
                        "cvss_score": cvss_score,
                        "summary": summary,
                        "url": html_url
                    })

                return vulnerabilities

        except Exception as e:
            print(f"An error occurred while fetching data from API: {e}")
            return []
