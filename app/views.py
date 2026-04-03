from django.shortcuts import render
from app.models import Amount,Order_History
from django.forms.models import model_to_dict

import razorpay
# Create your views here.
def landing(req):
    return render(req,'landing.html')


def payment_process(request):
    global amount
    if request.method == 'POST':
        t_amount = request.POST.get('amount')
        amount = int(t_amount) * 100  
        
        client = razorpay.Client(auth=("rzp_test_pr99iascS1WRtU", "UTDIzPGwICnAssu3Q3lk7zUi"))
        DATA = {
                    "amount": amount,
                    "currency": "INR",
                    "receipt": "receipt#1",
                    }
        payment = client.order.create(data=DATA)
        print(payment)
        Order_History.objects.create(order_id=payment.get('id'),amount=payment.get('amount'))
        return render(request, 'payment.html',{'payment':payment,'t_amount':t_amount})
    
def paymentstatus(req):
    if req.method=='POST':
        print(req.POST)  
        order_id= req.POST.get('razorpay_order_id')
        payment_id= req.POST.get('razorpay_payment_id')
        signature= req.POST.get('razorpay_signature')
        
        print(order_id, payment_id, signature) 
        old_history = Order_History.objects.get(order_id=order_id)
        print(int(old_history.amount),int(amount))
        if int(old_history.amount) == int(amount):
            old_history.payment_status = True
            old_history.razorpay_transaction_id = payment_id
            old_history.save()
            return render(req,'success.html')

