# products/models.py
from django.db import models


class Product(models.Model):
    name        = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price       = models.DecimalField(max_digits=10, decimal_places=2)
    stock       = models.PositiveIntegerField(default=0)
    image       = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering            = ['-created_at']
        verbose_name        = "Alaab"
        verbose_name_plural = "Alaabaha"


class Order(models.Model):

    STATUS_CHOICES = [
        ('pending',   'La Sugayo'),
        ('confirmed', 'La Xaqiijiyay'),
        ('delivered', 'La Geeyay'),
        ('cancelled', 'La Joojiyay'),
    ]

    customer_name = models.CharField(max_length=200, verbose_name="Magaca Macmiilka")
    phone         = models.CharField(max_length=20,  verbose_name="Telefoonka")
    address       = models.TextField(verbose_name="Cinwaanka Guri-geynta")
    email         = models.EmailField(blank=True, null=True, verbose_name="Iimaylka")

    product  = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        verbose_name="Alaabta La Dalbaday"
    )
    quantity    = models.PositiveIntegerField(default=1, verbose_name="Tirada")
    total_price = models.DecimalField(
        max_digits=10, decimal_places=2,
        verbose_name="Wadarta Qiimaha"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name="Xaaladda"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Waqtiga Dalabka")

    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.product.price
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Dalab #{self.pk} — {self.customer_name} ({self.get_status_display()})"

    class Meta:
        ordering            = ['-created_at']
        verbose_name        = "Dalab"
        verbose_name_plural = "Dalabyada"