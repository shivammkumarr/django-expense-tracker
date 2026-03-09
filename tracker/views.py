from django.shortcuts import render, redirect, get_object_or_404
from .models import Transaction

def home(request):
    if request.method == "POST":
        title = request.POST.get('title')
        amount = request.POST.get('amount')
        transaction_type = request.POST.get('transaction_type')

        Transaction.objects.create(
            title=title,
            amount=amount,
            transaction_type=transaction_type
        )

        return redirect('home')

    transactions = Transaction.objects.all()

    total_income = 0
    total_expense = 0

    for t in transactions:
        if t.transaction_type == "income":
            total_income += t.amount
        else:
            total_expense += t.amount

    balance = total_income - total_expense

    context = {
        'transactions': transactions,
        'total_income': total_income,
        'total_expense': total_expense,
        'balance': balance
    }

    return render(request, 'tracker/home.html', context)

def delete_transaction(request, id):
    transaction = get_object_or_404(Transaction, id=id)
    transaction.delete()
    return redirect('home')

def edit_transaction(request, id):

    transaction = get_object_or_404(Transaction, id=id)

    if request.method == "POST":

        transaction.title = request.POST.get('title')
        transaction.amount = request.POST.get('amount')
        transaction.transaction_type = request.POST.get('transaction_type')

        transaction.save()

        return redirect('home')

    return render(request, 'tracker/edit.html', {'transaction': transaction})

def home(request):

    filter_type = request.GET.get('type')

    if filter_type:
        transactions = Transaction.objects.filter(transaction_type=filter_type)
    else:
        transactions = Transaction.objects.all()

    return render(request, 'tracker/home.html', {'transactions': transactions})

