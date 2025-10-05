import os
import requests
from django.shortcuts import render, redirect
from .forms import LeadForm
from django.conf import settings
from .models import Lead

def lead_form(request):
    if request.method == 'POST':
        form = LeadForm(request.POST)
        if form.is_valid():
            lead = form.save()
            webhook_url = os.environ.get('N8N_WEBHOOK_URL','')
            payload = {
                'nome': lead.nome,
                'email': lead.email,
                'criado_em': lead.criado_em.isoformat()
            }
            try:
                requests.post(webhook_url, json=payload, timeout=5)
            except Exception:
                pass
            return redirect('success')
    else:
        form = LeadForm()
    return render(request, 'lead_form.html', {'form': form})

def success(request):
    return render(request, 'success.html')
