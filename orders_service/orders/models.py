from django.db import models


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending',   'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]

    # No FK real a Game porque son microservicios separados.
    # Guardamos el game_id como entero simple.
    game_id    = models.PositiveIntegerField()
    game_title = models.CharField(max_length=200, blank=True)   # snapshot del título
    game_price = models.DecimalField(max_digits=10, decimal_places=2, null=True)  # snapshot del precio

    quantity   = models.PositiveIntegerField(default=1)
    total      = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status     = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    user_id    = models.CharField(max_length=100, blank=True)   # sub del JWT

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'orders'

    def __str__(self):
        return f'Order #{self.pk} - game_id={self.game_id}'
