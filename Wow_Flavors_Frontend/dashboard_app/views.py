import requests

from django.shortcuts import render, redirect


CUSTOMERS_URL = "http://host.docker.internal:8002/customers/"
ORDERS_URL = "http://host.docker.internal:8001/orders/"
STOCK_URL = "http://host.docker.internal:8000/stock/"

# CUSTOMERS_URL = "http://localhost:8002/customers/"
# ORDERS_URL = "http://localhost:8001/orders/"
# STOCK_URL = "http://localhost:8000/stock/"


def dashboard(request):
    customers_count = "N/A"
    orders_count = "N/A"
    stock_count = "N/A"

    try:
        resp = requests.get(CUSTOMERS_URL)
        if resp.status_code == 200:
            customers_count = len(resp.json())
    except Exception as e:
        print("Customers API error:", e)

    try:
        resp = requests.get(ORDERS_URL)
        if resp.status_code == 200:
            orders_count = len(resp.json())
    except Exception as e:
        print("Orders API error:", e)

    try:
        resp = requests.get(STOCK_URL)
        if resp.status_code == 200:
            stock_count = len(resp.json())
    except Exception as e:
        print("Stock API error:", e)

    context = {
        "customers_count": customers_count,
        "orders_count": orders_count,
        "stock_count": stock_count,
    }
    return render(request, "dashboard/dashboard.html", context)


def customers_list(request):
    try:
        customers = requests.get(CUSTOMERS_URL).json()
    except Exception as e:
        print("Customers API error:", e)
        customers = []
    return render(request, "dashboard/customers.html", {"customers": customers})


def add_customer(request):
    if request.method == "POST":
        payload = {
            "customer_name": request.POST.get("customer_name"),
            "mobile": request.POST.get("mobile"),
        }
        requests.post(CUSTOMERS_URL, json=payload)
        return redirect("customers_list")
    return render(request, "dashboard/add_customer.html")


def edit_customer(request, customer_id):
    customer = requests.get(f"{CUSTOMERS_URL}{customer_id}/").json()

    if request.method == "POST":
        payload = {
            "customer_name": request.POST.get("customer_name"),
            "mobile": request.POST.get("mobile"),
        }
        requests.put(f"{CUSTOMERS_URL}{customer_id}/", json=payload)
        return redirect("customers_list")

    return render(request, "dashboard/edit_customer.html", {"customer": customer})


def delete_customer(request, customer_id):
    requests.delete(f"{CUSTOMERS_URL}{customer_id}/")
    return redirect("customers_list")


def orders_list(request):
    orders = requests.get(ORDERS_URL).json()
    customers = requests.get(CUSTOMERS_URL).json()

    customer_lookup = {c["id"]: c["customer_name"] for c in customers}

    for order in orders:
        order["customer_name"] = customer_lookup.get(order["customer_id"], "Not Found")

    return render(request, "dashboard/orders.html", {"orders": orders})


def add_order(request):
    customers = requests.get(CUSTOMERS_URL).json()
    stock_items = requests.get(STOCK_URL).json()

    if request.method == "POST":
        customer_id = request.POST.get("customer_id")
        stock_id = request.POST.get("stock_id")
        quantity = int(request.POST.get("quantity"))

        stock_resp = requests.get(f"{STOCK_URL}{stock_id}/").json()
        product_name = stock_resp["item_name"]
        unit_price = float(stock_resp["price"])
        total_price = unit_price * quantity

        payload = {
            "customer_id": customer_id,
            "stock_id": stock_id,
            "product_name": product_name,
            "unit_price": unit_price,
            "quantity": quantity,
            "total_price": total_price,
            "status": "pending"
        }

        response = requests.post(ORDERS_URL, json=payload)
        print("DEBUG ADD ORDER:", response.status_code, response.text)

        return redirect("orders_list")

    return render(request, "dashboard/add_order.html", {
        "customers": customers,
        "stock_items": stock_items
    })


def edit_order(request, order_id):
    order = requests.get(f"{ORDERS_URL}{order_id}/").json()
    customers = requests.get(CUSTOMERS_URL).json()
    stock_items = requests.get(STOCK_URL).json()

    if request.method == "POST":
        stock_id = int(request.POST.get("stock_id"))
        quantity = int(request.POST.get("quantity"))
        status = request.POST.get("status")

        stock_resp = requests.get(f"{STOCK_URL}{stock_id}/").json()
        product_name = stock_resp["item_name"]
        unit_price = float(stock_resp["price"])
        total_price = unit_price * quantity

        payload = {
            "customer_id": request.POST.get("customer_id"),
            "stock_id": stock_id,
            "product_name": product_name,
            "unit_price": unit_price,
            "quantity": quantity,
            "total_price": total_price,
            "status": status,
        }

        response = requests.put(f"{ORDERS_URL}{order_id}/", json=payload)
        print("DEBUG:", response.status_code, response.text)

        return redirect("orders_list")

    return render(request, "dashboard/edit_order.html", {
        "order": order,
        "customers": customers,
        "stock_items": stock_items
    })


def delete_order(request, order_id):
    requests.delete(f"{ORDERS_URL}{order_id}/")
    return redirect("orders_list")


def stock_list(request):
    try:
        stock = requests.get(STOCK_URL).json()
    except Exception as e:
        print("Stock API error:", e)
        stock = []
    return render(request, "dashboard/stock.html", {"stock": stock})


def add_stock(request):
    if request.method == "POST":
        payload = {
            "item_name": request.POST.get("item_name"),
            "quantity": request.POST.get("quantity"),
            "price": request.POST.get("price"),
        }
        response = requests.post(STOCK_URL, json=payload)
        print("DEBUG:", response.status_code, response.text)
        return redirect("stock_list")
    return render(request, "dashboard/add_stock.html")


def edit_stock(request, stock_id):
    stock_item = requests.get(f"{STOCK_URL}{stock_id}/").json()

    if request.method == "POST":
        payload = {
            "item_name": request.POST.get("item_name"),
            "quantity": request.POST.get("quantity"),
            "price": request.POST.get("price"),
        }
        response = requests.put(f"{STOCK_URL}{stock_id}/", json=payload)
        print("DEBUG:", response.status_code, response.text)
        return redirect("stock_list")

    return render(request, "dashboard/edit_stock.html", {"stock_item": stock_item})


def delete_stock(request, stock_id):
    requests.delete(f"{STOCK_URL}{stock_id}/")
    return redirect("stock_list")
