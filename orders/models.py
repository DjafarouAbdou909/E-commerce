from django.db import models
from products.models import Product


class Order(models.Model):
    STATUS_CHOICES = [
        ('en_attente',   'En attente'),
        ('confirme',     'Confirmée'),
        ('en_livraison', 'En livraison'),
        ('livree',       'Livrée'),
        ('annulee',      'Annulée'),
    ]

    customer_name  = models.CharField(max_length=200)
    customer_phone = models.CharField(max_length=20)
    status         = models.CharField(max_length=20, default='en_attente', choices=STATUS_CHOICES)
    total          = models.DecimalField(max_digits=10, decimal_places=0, default=0)
    updated_at     = models.DateTimeField(auto_now=True)
    created_at     = models.DateTimeField(auto_now_add=True)

    def calculer_total(self):
        self.total = sum(item.sous_total for item in self.items.all())
        self.save(update_fields=['total'])

    def __str__(self):
        return f"Commande #{self.pk} — {self.customer_name} ({self.get_status_display()})"

    class Meta:
        ordering = ['-created_at']


class OrderItem(models.Model):
    order      = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product    = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity   = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=0)

    @property
    def sous_total(self):
        return self.unit_price * self.quantity

    def __str__(self):
        return f"{self.product.name} * {self.quantity}"
