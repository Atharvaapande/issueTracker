from django.urls import path
from .views import create_user, create_issue, assign_user_to_issue, get_all_users, get_all_issues

urlpatterns = [
    path("create-user/", create_user),
    path("create-issue/", create_issue),
    path("assign-issue/", assign_user_to_issue),
    path("get-all-users/", get_all_users),
    path("get-all-issues/", get_all_issues)
]