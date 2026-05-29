from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    # 'self' faz o modelo se relacionar com ele mesmo.
    # symmetrical=True significa que se o Usuário A é amigo do Usuário B, B automaticamente é amigo de A.
    friends = models.ManyToManyField('self', blank=True, symmetrical=True)

    def __str__(self):
        return self.username