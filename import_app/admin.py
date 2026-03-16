from django.contrib import admin
from .models import Partida, Transportator, ComandaTransport


@admin.register(Partida)
class PartidaAdmin(admin.ModelAdmin):
    list_display = (
        'truck_no',
        'sender',
        'receiver',
        'data_descarcare',
        'data_plecare',
        'is_direct',
    )

    list_filter = ('truck_no', 'is_direct')
    search_fields = ('truck_no', 'sender', 'receiver')


admin.site.register(Transportator)
admin.site.register(ComandaTransport)