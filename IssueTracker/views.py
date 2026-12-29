from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from django.http import HttpResponse
from .models import User
import json

# Create your views here.
@csrf_exempt
def create_user(request):
    if request.method != "POST":
        return HttpResponse("Method not allowed", status = 405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return HttpResponse("Invalid JSON", status=400)
    
    name = (data.get("name") or "").strip()
    if not name:
        return HttpResponse("name is required", status=400)
    
    user = User.objects.create(name=name)     
    return HttpResponse(f"User created successfully! user id: {user.id}", status=201)