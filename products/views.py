from django.shortcuts import render
from .models import Product, Price


def product_list(request):
    products = Product.objects.all()
    product_data = []

    for product in products:
        # All prices ordered by time (for tracking)
        prices = Price.objects.filter(product=product).order_by('last_updated')

        # Latest & previous price (tracking)
        latest_price = prices.last()
        previous_price = prices[len(prices) - 2] if prices.count() > 1 else None

        price_change = None
        if latest_price and previous_price:
            if latest_price.price < previous_price.price:
                price_change = 'down'
            elif latest_price.price > previous_price.price:
                price_change = 'up'
            else:
                price_change = 'same'

        # ✅ LOWEST PRICE (comparison logic)
        lowest_price_obj = prices.order_by('price').first()
        lowest_price_value = lowest_price_obj.price if lowest_price_obj else None

        product_data.append({
            'product': product,
            'prices': prices,
            'latest_price': latest_price,
            'previous_price': previous_price,
            'price_change': price_change,
            'lowest_price_value': lowest_price_value,  # 👈 important
        })

    return render(request, 'products/product_list.html', {
        'product_data': product_data
    })
