from django.urls import path
from . import views


urlpatterns = [
    # --- Endpoints de Series ---
    path('', views.IndexView.as_view(), name='index'),
    path('serie', views.SeriesView.as_view(), name='series'),
    path('serie/<int:serie_id>', views.SerieDetailView.as_view()),


    # --- Endpoints de Categorías ---
    path('categorias/', views.CategoriaListCreateView.as_view(), name='categoria-list'),
    path('categorias/<int:pk>/', views.CategoriaDetailView.as_view(), name='categoria-detail'),


    # --- Endpoints de Productos ---
    path('productos/', views.ProductoListCreateView.as_view(), name='producto-list'),
    path('productos/<int:pk>/', views.ProductoDetailView.as_view(), name='producto-detail'),
]
