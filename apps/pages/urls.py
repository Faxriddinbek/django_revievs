from django.urls import path

from apps.pages.views import home_page_views

app_name = 'pages'

urlpatterns = [
    path('', home_page_views, name = 'home')
]