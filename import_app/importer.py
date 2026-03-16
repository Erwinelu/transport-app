import csv
from .models import Partida


def safe_float(value):
    try:
        if value is None:
            return None
        value = str(value).strip()
        if value == "":
            return None
        return float(value.replace(",", "."))
    except:
        return None


def import_csv(csv_path):
    Partida.objects.all().delete()

    created = 0
    total_read = 0

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)

        for row in reader:
            total_read += 1

            if len(row) < 9:
                continue

            sender = row[1].strip()
            receiver = row[2].strip()
            unloading_address = row[3].strip()
            weight = safe_float(row[4])
            cargo_details = row[5].strip()
            ldm = safe_float(row[6])
            warehouse = row[7].strip().lower()
            truck_no = row[8].strip()

            if warehouse != "bucharest":
                continue

            if not truck_no:
                continue

            Partida.objects.create(
                truck_no=truck_no,
                sender=sender,
                receiver=receiver,
                unloading_address=unloading_address,
                weight=weight,
                cargo_details=cargo_details,
                ldm=ldm,
                warehouse=warehouse,
                is_direct=False,   # momentan fix, îl automatizăm imediat
            )

            created += 1

    return {
        "rows_read": total_read,
        "created": created,
    }