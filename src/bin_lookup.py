import requests
import time

BASE_URL = "https://binlist.io/lookup/"

def lookup_bin(bin_number, api_key):
    headers = {
        "X-API-Key": api_key,
        "User-Agent": "CardClassificationProject/1.0"
    }

    try:
        response = requests.get(
            f"{BASE_URL}{bin_number}/",
            headers=headers,
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        if not data.get("success"):
            return {
                "BIN": bin_number,
                "Status": "Not Found"
            }

        return {
            "BIN": bin_number,
            "Matched IIN": data.get("number", {}).get("iin"),
            "Network": data.get("scheme"),
            "Type": data.get("type"),
            "Category": data.get("category"),
            "Bank": data.get("bank", {}).get("name"),
            "Country": data.get("country", {}).get("name"),
            "Country Code": data.get("country", {}).get("alpha2"),
            "Last Confirmed": data.get("record", {}).get("last_confirmed"),
            "Status": "Success"
        }

    except requests.RequestException as error:
        return {
            "BIN": bin_number,
            "Status": f"API Error: {str(error)}"
        }


def lookup_multiple_bins(bin_numbers, api_key, progress_callback=None):
    results = []

    for index, bin_number in enumerate(bin_numbers):
        result = lookup_bin(bin_number, api_key)
        results.append(result)

        if progress_callback:
            progress_callback((index + 1) / len(bin_numbers))

        # Respect the documented API rate limit.
        if index < len(bin_numbers) - 1:
            time.sleep(0.6)

    return results