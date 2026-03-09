from django.db import models

# Create your models here.

class Transaction(models.Model):
    Transaction_Type=(
        ("income", "Income"),
        ("expense","Expense"),
    )

    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_type = models.CharField(max_length=10, choices=Transaction_Type)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title
