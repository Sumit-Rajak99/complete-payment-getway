from django.db import models

# Create your models here.
class Amount(models.Model):
    ammount=models.IntegerField()

class Order_History(models.Model):
    order_id = models.CharField(max_length=50)
    amount= models.IntegerField()
    razorpay_transaction_id = models.CharField(max_length=100,blank=True)
    payment_status = models.BooleanField(default=False) 
