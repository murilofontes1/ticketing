from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.db import transaction
from .models import Event, Ticket, Notification
from .serializers import EventSerializer, TicketSerializer, NotificationSerializer, UserSerializer
from .permissions import IsAdminOrReadOnly, IsOwnerOrAdmin
from django.contrib.auth import get_user_model

User = get_user_model()

# Eventos
class EventListCreateView(generics.ListCreateAPIView):
    queryset = Event.objects.all().order_by('-start_time')
    serializer_class = EventSerializer
    permission_classes = (IsAdminOrReadOnly,)

class EventRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = (IsAdminOrReadOnly,)

# Clientes (usuários)
class ClientListCreateView(generics.ListCreateAPIView):
    queryset = User.objects.filter(is_staff=False)
    serializer_class = UserSerializer
    permission_classes = (permissions.IsAdminUser,)  # listar/criar apenas admin; ou ajuste conforme desejar

class ClientRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.filter(is_staff=False)
    serializer_class = UserSerializer
    permission_classes = (permissions.IsAuthenticated,)

# Ingressos (compra)
class TicketListCreateView(generics.ListCreateAPIView):
    queryset = Ticket.objects.all().order_by('-created_at')
    serializer_class = TicketSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        # usuários veem só seus ingressos (admins veem todos)
        user = self.request.user
        if user.is_staff:
            return Ticket.objects.all()
        return Ticket.objects.filter(buyer=user)

    def perform_create(self, serializer):
        event = serializer.validated_data['event']
        # garantir atomicidade e evitar oversell com select_for_update
        with transaction.atomic():
            ev = Event.objects.select_for_update().get(pk=event.pk)
            if ev.available_tickets <= 0:
                from rest_framework.exceptions import ValidationError
                raise ValidationError("Ingressos esgotados.")
            # decrementa
            ev.tickets_sold += 1
            ev.save()
            # cria ticket com preço do evento
            ticket = serializer.save(buyer=self.request.user, price=ev.ticket_price, status='paid')
            # cria notificação para o usuário
            Notification.objects.create(
                user=self.request.user,
                title=f"Ingresso comprado: {ev.title}",
                message=f"Você comprou 1 ingresso para {ev.title} em {ev.start_time}."
            )
            return ticket

class TicketRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer
    permission_classes = (IsOwnerOrAdmin,)

# Notificações
class NotificationListView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user).order_by('-created_at')

# endpoint para marcar como lido (APIView simples)
from rest_framework.views import APIView
class NotificationMarkReadView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request, pk):
        try:
            notif = Notification.objects.get(pk=pk, user=request.user)
        except Notification.DoesNotExist:
            return Response({"detail":"Notificação não encontrada."}, status=status.HTTP_404_NOT_FOUND)
        notif.is_read = True
        notif.save()
        return Response({"detail":"Marcado como lido."})