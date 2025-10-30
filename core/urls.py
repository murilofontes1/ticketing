from django.urls import path
from . import views

urlpatterns = [
    # Eventos
    path('events/', views.EventListCreateView.as_view(), name='events-list-create'),
    path('events/<int:pk>/', views.EventRetrieveUpdateDestroyView.as_view(), name='event-detail'),

    # Tickets
    path('tickets/', views.TicketListCreateView.as_view(), name='tickets-list-create'),
    path('tickets/<int:pk>/', views.TicketRetrieveUpdateDestroyView.as_view(), name='ticket-detail'),

    # Clientes
    path('clients/', views.ClientListCreateView.as_view(), name='clients-list-create'),
    path('clients/<int:pk>/', views.ClientRetrieveUpdateView.as_view(), name='client-detail'),

    # Notificações
    path('notifications/', views.NotificationListView.as_view(), name='notifications-list'),
    path('notifications/<int:pk>/read/', views.NotificationMarkReadView.as_view(), name='notification-mark-read'),
]
