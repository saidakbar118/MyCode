from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json

from .models import Contact, OfficeInfo, Portfolio
from .forms import ContactForm, PortfolioForm

def home(request):
    """Asosiy sahifa"""
    portfolios = Portfolio.objects.filter(is_active=True)
    office_info = OfficeInfo.objects.filter(is_active=True).order_by('order', 'id').first()
    context = {
        'portfolios': portfolios,
        'contact_form': ContactForm(),
        'office_info': office_info,
    }
    return render(request, 'index.html', context)

@csrf_exempt
@require_POST
def submit_contact(request):
    """Contact formani qabul qilish (AJAX uchun)"""
    try:
        data = json.loads(request.body)
        
        contact = Contact.objects.create(
            name=data.get('name'),
            email=data.get('email'),
            phone=data.get('phone'),
            service=data.get('service'),
            message=data.get('message')
        )
        
        # Email yuborish
        try:
            subject = f"Yangi xabar: {contact.name}"
            message = f"""
            Ism: {contact.name}
            Email: {contact.email}
            Telefon: {contact.phone}
            Xizmat turi: {contact.get_service_display()}
            
            Xabar:
            {contact.message}
            """
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                ['info@my-code.uz'],  # O'z emailingizni qo'ying
                fail_silently=True
            )
        except:
            pass
        
        return JsonResponse({
            'status': 'success',
            'message': 'Xabaringiz qabul qilindi! Tez orada siz bilan bog\'lanamiz.'
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=400)

@require_POST
def contact_form_view(request):
    """Contact form (oddiy POST)"""
    form = ContactForm(request.POST)
    if form.is_valid():
        contact = form.save()
        
        # Email yuborish
        try:
            subject = f"Yangi xabar: {contact.name}"
            message = f"""
            Ism: {contact.name}
            Email: {contact.email}
            Telefon: {contact.phone}
            Xizmat turi: {contact.get_service_display()}
            
            Xabar:
            {contact.message}
            """
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                ['info@my-code.uz'],
                fail_silently=True
            )
        except:
            pass
        
        messages.success(request, 'Xabaringiz qabul qilindi! Tez orada siz bilan bog\'lanamiz.')
    else:
        messages.error(request, 'Xatolik yuz berdi. Iltimos qaytadan urinib ko\'ring.')
    
    return redirect('home')

def portfolio_list(request):
    """Portfolio loyihalar ro'yxati"""
    portfolios = Portfolio.objects.filter(is_active=True)
    categories = Portfolio.CATEGORY_CHOICES
    
    # Kategoriya bo'yicha filtrlash
    category = request.GET.get('category')
    if category:
        portfolios = portfolios.filter(category=category)
    
    context = {
        'portfolios': portfolios,
        'categories': categories,
        'active_category': category
    }
    return render(request, 'portfolio_list.html', context)

def portfolio_detail(request, pk):
    """Bitta loyiha detali"""
    portfolio = get_object_or_404(Portfolio, pk=pk, is_active=True)
    context = {
        'portfolio': portfolio
    }
    return render(request, 'portfolio_detail.html', context)

@csrf_exempt
@require_POST
def add_portfolio(request):
    """Yangi loyiha qo'shish (AJAX)"""
    try:
        # Multipart form data uchun
        if request.FILES:
            form = PortfolioForm(request.POST, request.FILES)
        else:
            data = json.loads(request.body)
            form = PortfolioForm(data)
        
        if form.is_valid():
            portfolio = form.save()
            return JsonResponse({
                'status': 'success',
                'message': 'Loyiha muvaffaqiyatli qo\'shildi!',
                'data': {
                    'id': portfolio.id,
                    'title': portfolio.title
                }
            })
        else:
            return JsonResponse({
                'status': 'error',
                'errors': form.errors
            }, status=400)
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=400)
