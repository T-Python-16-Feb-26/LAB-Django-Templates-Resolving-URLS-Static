import requests
from django.conf import settings
from django.shortcuts import render


def show_main_page(request):
    return render(request, 'core/index.html')


def terms(request):
    return render(request, 'core/terms.html')


def search(request):
    query = request.GET.get("q", "").strip()
    results = []

    if query:
        try:
            response = requests.post(
                "https://google.serper.dev/search",
                headers={
                    "X-API-KEY": settings.SERPER_API_KEY,
                    "Content-Type": "application/json"
                },
                json={
                    "q": query
                },
                timeout=10
            )

            data = response.json()

            for item in data.get("organic", []):
                results.append({
                    "title": item.get("title"),
                    "url": item.get("link"),
                    "description": item.get("snippet"),
                })

        except Exception:
            results = []

    return render(request, "core/results.html", {
        "query": query,
        "results": results
    })