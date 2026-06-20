from django.urls import path
from . import views
from django.views.generic import TemplateView

urlpatterns = [
    path('',views.home,name='home'),
    path('scores/',views.add_calibration,name='add_calibration'),
    path('results/',views.calibration_list,name='calibration_list'),
    path('add/',views.add_operator,name='add_operator'),
    path('dash/',views.dashboard,name='dashboard'),
    path('api/', views.api_overview, name='api-overview'),
    path('events/',views.CalibrationEventList.as_view(),name="CalibrationEventList"),
    path('events/<int:pk>/', views.CalibrationEventUpdate.as_view(), name='event-update'),
    path('stats/', views.stats, name='stasts'),
]