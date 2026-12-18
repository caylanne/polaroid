from django.http import JsonResponse
from .models import Category, Product, SiteConfig


def products(request):
    data = []
    for p in Product.objects.filter(active=True):
        data.append({
            "id": p.id,
            "category": p.category_id,
            "name": p.name,
            "price": str(p.price),
            "items": [l.strip() for l in p.description.splitlines() if l.strip()],
            "image": request.build_absolute_uri(p.image.url) if p.image else None,
        })
    return JsonResponse(data, safe=False)


def config(request):
    c = SiteConfig.objects.first() or SiteConfig()
    return JsonResponse({
        "store_name": c.store_name, "tagline": c.tagline,
        "whatsapp": c.whatsapp, "instagram_url": c.instagram_url,
    })


def categories(request):
    used = set(Product.objects.filter(active=True).values_list("category_id", flat=True))
    data = [{"id": c.id, "name": c.name} for c in Category.objects.all() if c.id in used]
    return JsonResponse(data, safe=False)
