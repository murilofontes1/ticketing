from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Event, Ticket, Notification

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)
    class Meta:
        model = User
        fields = ('id','username','email','password','first_name','last_name','phone')

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

class EventSerializer(serializers.ModelSerializer):
    available_tickets = serializers.IntegerField(read_only=True, source='available_tickets')
    class Meta:
        model = Event
        fields = '__all__'

class TicketSerializer(serializers.ModelSerializer):
    buyer = UserSerializer(read_only=True)
    class Meta:
        model = Ticket
        fields = ('id','event','buyer','price','status','seat','created_at')
        read_only_fields = ('price','status','buyer','created_at')

    def validate(self, data):
        event = data.get('event')
        if event.available_tickets <= 0:
            raise serializers.ValidationError("Não há ingressos disponíveis para este evento.")
        return data

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'
        read_only_fields = ('user','created_at')