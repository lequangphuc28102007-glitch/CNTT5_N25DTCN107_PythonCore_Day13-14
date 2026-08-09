import re

raw_products = [
    {"product_code": "P301", "name": "Laptop Dell XPS", "price": 25000000, "stock": 10, "status": "available"},
    {"product_code": " p101 ", "name": "Chuột Logitech", "price": 500000, "stock": 50, "status": "available"},
    {"product_code": "P202", "name": "Màn hình LG 27", "price": 6000000, "stock": 0, "status": "out_of_stock"},
    {"product_code": "P102", "name": "Bàn phím Cơ", "price": 1200000, "stock": 15, "status": "available"},
    {"product_code": "P302", "name": "Tai nghe Sony", "price": 3500000, "stock": 8, "status": "available"}
]

raw_orders = [
    {"order_code": "ORD001", "customer": "Nguyễn Văn A", "amount": 15000000, "status": "COMPLETED"},
    {"order_code": "ORD002", "customer": "Trần Thị B", "amount": 2500000, "status": "COMPLETED"},
    {"order_code": "ORD003", "customer": "Lê Văn C", "amount": 8000000, "status": "PENDING"},
    {"order_code": "ORD004", "customer": "Phạm Văn D", "amount": 45000000, "status": "COMPLETED"}
]


def clean_and_validate_products(products):
    valid_products = []
    pattern = r'^[P]\d{3}$'  
    
    for item in products:
        cleaned_item = item.copy()
        code = cleaned_item["product_code"].strip().upper()
        cleaned_item["product_code"] = code
        
        if re.match(pattern, code):
            valid_products.append(cleaned_item)
            
    return valid_products


def binary_search_product(products, target_code):
    """
    """
    left = 0
    right = len(products) - 1
    target = target_code.strip().upper()
    
    while left <= right:
        mid = (left + right) // 2
        mid_code = products[mid]["product_code"]
        
        if mid_code == target:
            return products[mid]
        elif mid_code < target:
            left = mid + 1
        else:
            right = mid - 1
            
    return None


def sort_products_by_price_desc(products):
    if len(products) <= 1:
        return products
    
    mid = len(products) // 2
    left_half = sort_products_by_price_desc(products[:mid])
    right_half = sort_products_by_price_desc(products[mid:])
    
    return _merge_desc(left_half, right_half)

def _merge_desc(left, right):
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i]["price"] >= right[j]["price"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
            
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def analyze_order_stats(orders):
    total_revenue = 0
    max_order = None
    max_amount = -1
    
    for order in orders:
        if order.get("status") == "COMPLETED":
            amount = order.get("amount", 0)
            total_revenue += amount
            
            if amount > max_amount:
                max_amount = amount
                max_order = order
                
    return {
        "total_revenue": total_revenue,
        "max_order": max_order
    }