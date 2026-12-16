import os
import requests
from typing import Optional, Dict, Any

FACT_CHECK_ENDPOINT = "https://factchecktools.googleapis.com/v1alpha1/claims:search"

def verify_claim(query_text: str, api_key: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """
    Queries the Google Fact Check Tools API endpoint for existing fact-check reviews.
    
    Args:
        query_text (str): News text or claim headline to verify.
        api_key (str, optional): Google API Key. Defaults to FACT_CHECK_API_KEY env variable.
        
    Returns:
        Optional[dict]: Dictionary with claimant, publisher, rating, url, and claim_text,
                        or None if unverified / no key provided / API error occurs.
    """
    if not query_text or not query_text.strip():
        return None

    # Resolve API Key from argument or environment variable
    key = api_key or os.getenv("FACT_CHECK_API_KEY")
    if not key:
        # Graceful fallback: return None if API key is not configured
        return None

    params = {
        "query": query_text.strip(),
        "key": key,
        "languageCode": "en"
    }

    try:
        response = requests.get(FACT_CHECK_ENDPOINT, params=params, timeout=5)
        if response.status_code != 200:
            return None

        data = response.json()
        claims = data.get("claims", [])
        if not claims:
            return None

        # Pick the most relevant claim review
        claim = claims[0]
        claim_reviews = claim.get("claimReview", [{}])
        review = claim_reviews[0] if claim_reviews else {}

        claimant = claim.get("claimant", "Unknown")
        publisher = review.get("publisher", {}).get("name", "Unknown")
        rating = review.get("textualRating", "Unverified")
        url = review.get("url", "")
        claim_text = claim.get("text", query_text)

        return {
            "claimant": claimant,
            "publisher": publisher,
            "rating": rating,
            "url": url,
            "claim_text": claim_text
        }

    except Exception:
        # Gracefully swallow connection timeouts, network issues, or JSON parse errors
        return None

if __name__ == "__main__":
    test_query = "The earth is flat"
    result = verify_claim(test_query)
    print("Fact Check Service Verification Test:")
    print("Result (without API key fallback):", result)
