from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib import messages
from .models import *

def home(request):
    if request.method== 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        company = request.POST.get('company')
        phone = request.POST.get('phone')
        team_size = request.POST.get('team_size')
        message = request.POST.get('message')
        
        DemoBooking.objects.create(
            name=name,
            email=email,
            company=company,
            phone=phone,
            team_size=team_size,
            message=message
        )
        return render(request,'home.html',{'success': "data saved "})
    return render(request,'home.html')

def features_page(request):
    return render(request, 'features.html')

def pricing_page(request):
    return render(request, 'pricing.html')

def about_page(request):
    return render(request, 'about.html')

def contact_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        company = request.POST.get('company')
        message = request.POST.get('message')
        
        ContactSubmission.objects.create(
            name=name,
            email=email,
            phone=phone,
            company=company,
            message=message
        )
        
        return JsonResponse({'status': 'success', 'message': 'Thank you for your message!'})
    
    return render(request, 'contact.html')


    
def start_trial(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        company = request.POST.get('company')
        password = request.POST.get('password')
        plan = request.POST.get('plan')
        
        TrialUser.objects.create(
            name=name,
            email=email,
            company=company,
            password=password,
            plan=plan
        )
        
        return JsonResponse({'status': 'success', 'message': 'Trial started successfully!'})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request'})