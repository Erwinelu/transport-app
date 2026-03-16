from django.db import models


# ==============================
# PARTIDE (marfa importata)
# ==============================

class Partida(models.Model):
    truck_no = models.CharField(max_length=100)

    sender = models.CharField(max_length=255)
    receiver = models.CharField(max_length=255)
    unloading_address = models.TextField()

    weight = models.FloatField(null=True, blank=True)
    cargo_details = models.TextField(blank=True)
    ldm = models.FloatField(null=True, blank=True)
    
    warehouse = models.CharField(max_length=100, blank=True, null=True)

    data_descarcare = models.DateField(null=True, blank=True)
    data_plecare = models.DateField(null=True, blank=True)
    auto_plecare = models.CharField(max_length=255, blank=True, null=True)
    mentiuni_ro = models.TextField(blank=True)

    is_direct = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.truck_no} | {self.sender} → {self.receiver}"


# ==============================
# TRANSPORTATOR (doar numele)
# ==============================

class Transportator(models.Model):
    nume = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.nume


# ==============================
# ADRESA DESCARCARE (reutilizabila)
# ==============================

class AdresaDescarcare(models.Model):
    destinatar = models.CharField(max_length=255)
    adresa = models.TextField()
    telefon = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.destinatar} – {self.adresa}"


class ComandaTransport(models.Model):

    partida = models.ManyToManyField(
    Partida,
    related_name="comenzi"
)

    # numerotare
    numar_comanda = models.CharField(max_length=50)
    numar_iesire = models.PositiveIntegerField(unique=True)

    transportator = models.ForeignKey(
        Transportator,
        on_delete=models.PROTECT
    )

    client = models.CharField(max_length=255, blank=True)

    adresa_strada = models.CharField(max_length=255, blank=True)
    adresa_localitate = models.CharField(max_length=255, blank=True)
    adresa_judet = models.CharField(max_length=255, blank=True)

    # ADRESA INCARCARE (editabila)
    adresa_incarcare = models.TextField(
        default="LAGOUDAKIS SRL\nBd Timisoara 100 S\nBucuresti – sector 6"
    )

    # REFERINTA
    referinta = models.CharField(
        max_length=200,
        default="///",
        blank=True
    )

    # DATA INCARCARE
    data_incarcare = models.DateField(
        null=True,
        blank=True
    )

    # DATA DESCARCARE
    data_descarcare = models.DateField(
        null=True,
        blank=True
    )

    # TARIF
    tarif = models.CharField(
        max_length=100,
        blank=True
    )

    # OBSERVATII
    observatii = models.TextField(
        blank=True
    )

    # DATA COMANDA
    data_comanda = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Comanda {self.numar_comanda}-{self.numar_iesire}"