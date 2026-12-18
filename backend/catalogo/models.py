from django.db import models


class Category(models.Model):
    name = models.CharField("Nome", max_length=60)
    order = models.PositiveIntegerField("Ordem", default=0, help_text="Menor número aparece primeiro")

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, verbose_name="Categoria", null=True, blank=True,
                                 on_delete=models.SET_NULL, related_name="products")
    name = models.CharField("Nome", max_length=120)
    price = models.DecimalField("Preço (R$)", max_digits=8, decimal_places=2)
    description = models.TextField("O que contém", blank=True, help_text="Um item por linha. Ex.: 5 fotos polaroids")
    image = models.ImageField("Foto", upload_to="products/", blank=True)
    active = models.BooleanField("Visível no site", default=True)
    order = models.PositiveIntegerField("Ordem", default=0, help_text="Menor número aparece primeiro")

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"

    def __str__(self):
        return self.name


class SiteConfig(models.Model):
    store_name = models.CharField("Nome da loja", max_length=80, default="Memórias Polaroid")
    tagline = models.CharField("Frase de destaque", max_length=160, default="Presentes personalizados feitos com carinho 💙")
    whatsapp = models.CharField("WhatsApp (com DDD, só números)", max_length=20, default="5583999999999",
                                help_text="Ex.: 5583999999999 (55 + DDD + número)")
    instagram_url = models.URLField("Link do Instagram", default="https://instagram.com/memoriasepolaroid")

    class Meta:
        verbose_name = "Configurações do site"
        verbose_name_plural = "Configurações do site"

    def __str__(self):
        return "Configurações do site"
