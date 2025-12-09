from django.db import models
from django.utils import timezone
from core.managers import ActiveManager 

# Base para Soft Delete e controle de datas
class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)  
    updated_at = models.DateTimeField(auto_now=True)  
    is_deleted = models.BooleanField(default=False)      
    deleted_at = models.DateTimeField(null=True, blank=True)
    
    objects = ActiveManager()
    
    all_objects = models.Manager()

    class Meta:
        abstract = True  # não cria tabela no banco

    def delete(self, using=None, keep_parents=False):
        """Soft delete: marca como deletado em vez de remover"""
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save()


    def restore(self):
        """Restaura um item deletado"""
        self.is_deleted = False
        self.deleted_at = None
        self.save()


class Receita(BaseModel):
    descricao = models.CharField(max_length=255)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data = models.DateField()
    categoria = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.descricao} - R$ {self.valor}"


class Despesa(BaseModel):
    descricao = models.CharField(max_length=255)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data = models.DateField()
    categoria = models.CharField(max_length=100)
    pago = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.descricao} - R$ {self.valor}"


class Relatorio(BaseModel):
    mes = models.IntegerField()
    ano = models.IntegerField()
    total_receitas = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_despesas = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    saldo = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"Relatório {self.mes}/{self.ano}"

