from django.core.management.base import BaseCommand
from catalogo.models import Category, Product, SiteConfig


class Command(BaseCommand):
    help = "Cria configurações e produtos de exemplo (sem fotos)"

    def handle(self, *a, **kw):
        SiteConfig.objects.get_or_create(pk=1)
        boxes, _ = Category.objects.get_or_create(name="Boxes", defaults=dict(order=1))
        Product.objects.get_or_create(name="Box Love", defaults=dict(
            category=boxes, price=69, order=1,
            description="2 Chaveirinhos Casal\n8 Fotos Polaroid\n1 Ursinho chaveiro fofo\n2 KitKat\n1 Coração de balão\n1 Caixa MDF\nTemas personalizados"))
        Product.objects.get_or_create(name="Box Polaroid", defaults=dict(
            category=boxes, price=39, order=2,
            description="5 fotos polaroids\n1 Potinho do amor\n2 Chocolates sabores sortidos: Amor Carioca, Sonho de Valsa ou Ouro Branco\n1 caixa box MDF personalizada"))
        self.stdout.write("Pronto!")
