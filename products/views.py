from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from .models import Product, Feedback


def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})


def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    feedbacks = Feedback.objects.filter(product=product)

    if request.method == 'POST':
        rating = request.POST['rating']
        comment = request.POST['comment']
        Feedback.objects.create(
            product=product,
            rating=rating,
            comment=comment
        )
        return redirect('product_detail', product_id=product.id)

    return render(request, 'products/product_detail.html', {
        'product': product,
        'feedbacks': feedbacks
    })


@staff_member_required
def feedback_report(request):
    feedbacks = Feedback.objects.all()
    return render(request, 'reports/feedback_report.html', {
        'feedbacks': feedbacks
    })
