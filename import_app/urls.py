from django.urls import path
from . import views

urlpatterns = [
    path("", views.camioane, name="camioane"),
    path("camion/<path:truck_no>/", views.camion_detail, name="camion_detail"),
    path("test-import-csv/", views.test_import_csv, name="test_import_csv"),
    path("creeaza-comanda/", views.creeaza_comanda_select, name="creeaza_comanda_select"),
    path("creeaza-comanda-config/", views.creeaza_comanda_config, name="creeaza_comanda_config"),
]