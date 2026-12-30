from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from django.http import HttpResponse
from .models import User, Issue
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

@csrf_exempt
def create_issue(request):
    if request.method != "POST":
        return HttpResponse("Method not allowed", status=405)
    
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return HttpResponse("Invalid Json", status=400)

    name = (data.get("name") or "").strip()
    if not name:
        return HttpResponse("name is required", status=400)
    
    description = (data.get("description") or "").strip()

    assigneed_user = data.get("assigneed_user") or None

    issue = Issue.objects.create(name=name,description=description,assigneed_user=assigneed_user)
    return HttpResponse(f"Issue created successfully! issue id: {issue.id}", status=201)

@csrf_exempt
def assign_user_to_issue(request):
    if request.method != "PATCH":
        return HttpResponse("Method is not allowed", status=405)
    
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return HttpResponse("Invalid JSON", status=400)
   
    issue_id = data.get("issue_id") or None
    user_id = data.get("user_id") or None

    if not issue_id:
        return HttpResponse("issue_id is required", status=400)
    
    if not user_id:
        return HttpResponse("user_id is required", status=400)
    
    user = User.objects.filter(id=user_id).first()
    if not user:
        return HttpResponse("User dosen't exist", status=404)
    
    issue = Issue.objects.filter(id=issue_id).first()
    if not issue:
        return HttpResponse("Issue dosen't exist", status=404)

    issue.assigneed_user = user     
    issue.save()
    return HttpResponse("User assigned to issue successfully!", status=200)
    
@csrf_exempt
def get_all_users(request):
    if request.method != "GET":
        return HttpResponse("Method is not allowed", status=405)
    users = User.objects.all()
    users_list = []
    for user in users:
        users_list.append({
            "id": user.id,
            "name": user.name,
        })
    return HttpResponse(json.dumps(users_list), status=200)

@csrf_exempt
def get_all_issues(request):
    if request.method != "GET":
        return HttpResponse("Method not allowed", status=405)
    
    issues = Issue.objects.all()
    issue_list = []
    for issue in issues:
        issue_list.append({
            "id": issue.id,
            "name": issue.name,
            "description": issue.description,
            "assigned_user":issue.assigneed_user.id if issue.assigneed_user else None,
            "created_at":issue.created_at.isoformat(),
            "updated_at":issue.updated_at.isoformat()
        })
    return HttpResponse(json.dumps(issue_list), status=200)

