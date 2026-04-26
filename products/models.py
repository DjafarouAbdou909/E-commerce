from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=False)
    stock = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class CommandeProduct(models.Model):
    STATUT = [
        ('en_attente', 'En attente'),
        ('confirme', 'Confirmée'),
        ('en_livraison', 'En livraison'),
        ('livree', 'Livrée'),
        ('annulee', 'Annulée')
    ]

    name_client = models.CharField(max_length=100)
    nummber = models.CharField(max_length=20)
    statut = models.CharField(max_length=20, choices=STATUT, default='en_attente')
    totale  = models.DecimalField(max_digits=10, decimal_places=0, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    modifie = models.DateTimeField(auto_now=True)

    class Meta:
        ordering=['-created_ad']