from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
import requests
from django.conf import settings

# Login view
def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        default_username = "admin"
        default_password = "12345"

        if username == default_username and password == default_password:
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid Credentials!')

    return render(request, "index.html")

# Register view
def register(request):
    return render(request, "register.html")

# Dashboard view
def dashboard(request):
    return render(request, "dashboard.html")

# Shopify data API view
def get_shopify_data(request):
    headers = {
        "X-Shopify-Access-Token": settings.SHOPIFY_ACCESS_TOKEN,
        "Content-Type": "application/json"
    }

    # Shopify Orders API URL
    url = f"https://{settings.SHOPIFY_STORE}/admin/api/{settings.SHOPIFY_API_VERSION}/orders.json?status=any"

    try:
        response = requests.get(url, headers=headers)
    except Exception as e:
        return JsonResponse({"error": "Failed to connect to Shopify", "details": str(e)})

    # Debugging info in terminal
    print("Shopify API Status:", response.status_code)
    print("Shopify API Response (first 300 chars):", response.text[:300])

    # Try to parse JSON safely
    try:
        data = response.json()
    except Exception as e:
        return JsonResponse({
            "error": "Invalid JSON from Shopify",
            "status_code": response.status_code,
            "response_snippet": response.text[:300],
            "details": str(e)
        })

    # If Shopify returned an error in JSON
    if "errors" in data:
        return JsonResponse({"error": "Shopify API error", "details": data["errors"]})

    # Calculate earnings
    orders = data.get("orders", [])
    total_earnings = sum(float(order.get("total_price", 0)) for order in orders)
    profits = total_earnings * 0.4  # Example logic
    losses = total_earnings * 0.1
    pending = total_earnings - (profits + losses)

    return JsonResponse({
        "earnings": round(total_earnings, 2),
        "profits": round(profits, 2),
        "loss": round(losses, 2),
        "pending": round(pending, 2)
    })
