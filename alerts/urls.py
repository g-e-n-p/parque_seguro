# alerts/urls.py
from django.urls import path
from .views import alerts_home, alert_new, alerts_geojson

app_name = "alerts"

urlpatterns = [
    path('', alerts_home, name='home'),
    path('nueva/', alert_new, name='new'),
    path('geojson/', alerts_geojson, name='geojson'),  # ← API para el mapa
]
