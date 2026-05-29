# chat/models.py
from django.db import models
from django.conf import settings

class Server(models.Model):
    name = models.CharField(max_length=100)
    # O criador/dono do servidor
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='owned_servers'
    )
    # Membros que fazem parte do servidor (Muitos usuários podem estar em muitos servidores)
    members = models.ManyToManyField(
        settings.AUTH_USER_MODEL, 
        related_name='joined_servers', 
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Channel(models.Model):
    # Todo canal pertence a exatamente um Servidor
    server = models.ForeignKey(
        Server, 
        on_delete=models.CASCADE, 
        related_name='channels'
    )
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.server.name} - #{self.name}"


class Message(models.Model):
    # Toda mensagem pertence a um Canal específico
    channel = models.ForeignKey(
        Channel, 
        on_delete=models.CASCADE, 
        related_name='messages'
    )
    # Quem enviou a mensagem
    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='messages'
    )
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['timestamp'] # Garante que as mensagens venham em ordem cronológica

    def __str__(self):
        return f"{self.sender.username}: {self.content[:30]}"