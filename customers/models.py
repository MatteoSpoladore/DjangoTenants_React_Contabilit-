from django.db import models
from django_tenants.models import TenantMixin, DomainMixin


class Client(TenantMixin):
    nome = models.CharField(max_length=100)
    pagato_fino = models.DateField(null=True, blank=True)
    in_prova = models.BooleanField(default=True)

    auto_create_schema = True  # crea lo schema automaticamente


class Domain(DomainMixin):
    pass
