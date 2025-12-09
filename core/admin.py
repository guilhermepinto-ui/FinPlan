from django.contrib import admin

from .models import Receita, Despesa, Relatorio


@admin.register(Receita)
class ReceitaAdmin(admin.ModelAdmin):
	list_display = ("descricao", "valor", "data", "categoria", "is_deleted")
	list_filter = ("categoria", "data", "is_deleted")


@admin.register(Despesa)
class DespesaAdmin(admin.ModelAdmin):
	list_display = ("descricao", "valor", "data", "categoria", "pago", "is_deleted")
	list_filter = ("categoria", "data", "pago", "is_deleted")


@admin.register(Relatorio)
class RelatorioAdmin(admin.ModelAdmin):
	list_display = ("mes", "ano", "total_receitas", "total_despesas", "saldo")
