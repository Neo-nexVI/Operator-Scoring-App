"""
URL configuration for scoring_app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.http import HttpResponse
from django.views.static import serve
import os
from django.conf import settings

def serve_docs(request, path=''):
    if not path:
        path = 'index.html'
    elif '.' not in os.path.basename(path):
        path = path.rstrip('/') + '/index.html'
        
    document_root = os.path.join(settings.BASE_DIR, 'site')
    full_path = os.path.join(document_root, path)
    print(f"PATH: {path}")
    print(f"FULL PATH: {full_path}")
    print(f"EXISTS: {os.path.exists(full_path)}")
    return serve(request, path, document_root=document_root)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('dashboard.urls')),

    # Documentation Routes
    path ('docs/', serve_docs, name='docs_home'),
    re_path(r'^docs/(?P<path>.*)$', serve_docs, name='docs_page'),
]
