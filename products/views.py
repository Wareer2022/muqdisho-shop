from django.shortcuts import render

# Create your views here.
# products/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models  import Product, Order
from .forms   import OrderForm


def product_list(request):
    """Bogga hore — muuji dhammaan alaabta la heli karo."""

    products = Product.objects.filter(stock__gt=0).order_by('-created_at')

    return render(request, 'products/product_list.html', {
        'products': products,
    })


def order_create(request, pk):
    """Foomka dalabka — macmiilku wuxuu buuxiyaa macluumaadkiisa."""

    product = get_object_or_404(Product, pk=pk)

    # Hubi in alaabtu kaydka ku jirto
    if product.stock < 1:
        messages.error(request, "Waxaan ka xumahay, alaabtan waa dhamaaday.")
        return redirect('product_list')

    if request.method == 'POST':
        form = OrderForm(request.POST, product=product)

        if form.is_valid():
            order = form.save(commit=False)
            order.product = product
            # total_price waxaa xisaabiya models.py save()
            order.save()

            # Yaree kaydka
            product.stock -= order.quantity
            product.save()

            messages.success(
                request,
                f"✅ Dalabkaaga #{order.pk} waa la qaatay! "
                "Saacad 1–3 gudahood ayaad heli doontaa."
            )
            return redirect('order_success', pk=order.pk)

    else:
        form = OrderForm(product=product)

    return render(request, 'products/order_form.html', {
        'form'   : form,
        'product': product,
    })


def order_success(request, pk):
    """Bogga xaqiijinta — muuji faahfaahinta dalabka."""

    order = get_object_or_404(Order, pk=pk)

    return render(request, 'products/order_success.html', {
        'order': order,
    })