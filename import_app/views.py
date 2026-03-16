from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Partida, ComandaTransport, Transportator
from .google_numbers import get_next_numbers
from .importer import import_csv
from .address_parser import parse_address, extract_contact
from .word_generator import generate_comanda_word
import os


def camioane(request):
    """
    Lista camioane împărțite în active și plecate
    """

    truck_numbers = (
        Partida.objects
        .exclude(truck_no__isnull=True)
        .exclude(truck_no__exact="")
        .values_list("truck_no", flat=True)
        .distinct()
    )

    camioane_active = []
    camioane_plecate = []

    for truck in truck_numbers:
        partide = Partida.objects.filter(truck_no=truck)

        total = partide.count()
        plecate = partide.filter(data_plecare__isnull=False).count()

        if total > 0 and total == plecate:
            camioane_plecate.append(truck)
        else:
            camioane_active.append(truck)

    return render(request, "import_app/camioane.html", {
        "camioane_active": sorted(camioane_active),
        "camioane_plecate": sorted(camioane_plecate),
    })


def camion_detail(request, truck_no):
    """
    Detaliu camion + partidele lui
    """

    if request.method == "POST":
        partida_id = request.POST.get("partida_id")

        if partida_id:
            p = Partida.objects.get(id=partida_id)

            if "data_plecare" in request.POST:
                p.data_plecare = request.POST.get("data_plecare") or None

            if "data_descarcare" in request.POST:
                p.data_descarcare = request.POST.get("data_descarcare") or None

            if "mentiuni_ro" in request.POST:
                p.mentiuni_ro = request.POST.get("mentiuni_ro")

            if "auto_plecare" in request.POST:
                p.auto_plecare = request.POST.get("auto_plecare")

            p.save()

    partide = (
        Partida.objects
        .filter(truck_no=truck_no)
        .order_by("id")
    )

    return render(request, "import_app/camion_detail.html", {
        "truck_no": truck_no,
        "partide": partide
    })


def test_import_csv(request):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(base_dir, "import_app", "data", "test_import.csv")

    result = import_csv(csv_path)
    return HttpResponse(f"CSV import OK: {result}")


def creeaza_comanda_select(request):

    if request.method == "POST":

        partida_ids = request.POST.getlist("partide")

        if not partida_ids:
            return redirect("camioane")

        request.session["selected_partide"] = partida_ids

        return redirect("creeaza_comanda_config")

    return redirect("camioane")

def creeaza_comanda_config(request):

    partida_ids = request.session.get("selected_partide")

    if not partida_ids:
        return redirect("camioane")

    partide = Partida.objects.filter(id__in=partida_ids)
    transportatori = Transportator.objects.all()

    if request.method == "POST":

        transportator_id = request.POST.get("transportator")
        transportator_custom = request.POST.get("transportator_custom")

        adresa_incarcare = request.POST.get("adresa_incarcare")
        referinta = request.POST.get("referinta")
        data_incarcare = request.POST.get("data_incarcare")
        data_descarcare = request.POST.get("data_descarcare")
        tarif = request.POST.get("tarif")
        observatii = request.POST.get("observatii")

        # transportator manual
        if transportator_custom:

            transportator = Transportator.objects.create(
                nume=transportator_custom
            )

        # transportator dropdown
        elif transportator_id:

            transportator = Transportator.objects.get(id=transportator_id)

        else:
            return HttpResponse("Selectează sau introdu un transportator.")

        # numere din Google Sheet
        nr_comanda, nr_iesire = get_next_numbers()

        # verificare duplicate
        while ComandaTransport.objects.filter(numar_iesire=nr_iesire).exists():
            nr_iesire += 1

        # creare comanda
        comanda = ComandaTransport.objects.create(
            numar_iesire=nr_iesire,
            numar_comanda=str(nr_comanda),
            transportator=transportator,
            adresa_incarcare=adresa_incarcare,
            referinta="///",
            data_incarcare=data_incarcare or None,
            data_descarcare=data_descarcare or None,
            tarif=tarif,
            observatii=observatii,
        )

        # legare partide
        comanda.partida.set(partide)

        # luam prima partida pentru datele destinatarului
        prima_partida = partide.first()

        receiver = prima_partida.receiver
        unloading = prima_partida.unloading_address

        # parsare adresa
        parsed = parse_address(receiver, unloading)

        # extragere contact
        phone, person = extract_contact(unloading)

        client = parsed["client"]

        if phone:
            if person:
                client_final = f"{client} - {phone}, {person}"
            else:
                client_final = f"{client} - {phone}"
        else:
            client_final = client

        # salvam pe comanda
        comanda.client = client_final
        comanda.adresa_strada = f"str. {parsed['street']} nr. {parsed['number']}"
        comanda.adresa_localitate = f"comuna {parsed['city']}"
        comanda.adresa_judet = f"jud. {parsed['county']}"

        comanda.save()

        file_path = generate_comanda_word(comanda)

        with open(file_path, "rb") as f:
            response = HttpResponse(
                f.read(),
                content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )

        response["Content-Disposition"] = f'attachment; filename="comanda_{comanda.numar_iesire}.docx"'

        # curatare sesiune
        del request.session["selected_partide"]

        return response
    return render(request, "import_app/creeaza_comanda.html", {
    "partide": partide,
    "transportatori": transportatori
})        

