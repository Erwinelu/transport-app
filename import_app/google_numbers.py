import datetime
import os

import gspread
from google.oauth2.service_account import Credentials
from django.conf import settings


# ID-ul Google Sheet
SPREADSHEET_ID = "13kRrlMJk2WlYosZoTyV0aGMiurDQpwK354t0eecnB28"

# Path sigur către credentials
CREDENTIALS_FILE = os.path.join(
    settings.BASE_DIR,
    "credentials",
    "google_credentials.json"
)


def get_current_sheet_name():
    """
    Returnează numele foii pentru luna curentă
    ex: 'Martie 2026'
    """
    today = datetime.date.today()

    luni = {
        1: "Ianuarie",
        2: "Februarie",
        3: "Martie",
        4: "Aprilie",
        5: "Mai",
        6: "Iunie",
        7: "Iulie",
        8: "August",
        9: "Septembrie",
        10: "Octombrie",
        11: "Noiembrie",
        12: "Decembrie",
    }

    return f"{luni[today.month]} {today.year}"


def get_next_numbers():
    """
    Ia ultimul număr din coloanele A și B,
    generează următoarele numere,
    scrie DOAR în coloanele A-C din primul tabel.
    """

    scopes = ["https://www.googleapis.com/auth/spreadsheets"]

    credentials = Credentials.from_service_account_file(
        CREDENTIALS_FILE,
        scopes=scopes
    )

    client = gspread.authorize(credentials)
    spreadsheet = client.open_by_key(SPREADSHEET_ID)

    sheet_name = get_current_sheet_name()
    worksheet = spreadsheet.worksheet(sheet_name)

    # Luăm doar coloana A (nr_comanda)
    col_a = worksheet.col_values(1)

    if len(col_a) <= 1:
        raise Exception("Nu există suficiente date în sheet.")

    # Ultimele numere
    last_nr_comanda = int(col_a[-1])

    col_b = worksheet.col_values(2)
    last_nr_iesire = int(col_b[-1])

    # Generăm următoarele
    new_nr_comanda = last_nr_comanda + 1
    new_nr_iesire = last_nr_iesire + 1

    today_str = datetime.date.today().strftime("%d.%m")

    # Găsim primul rând liber din primul tabel
    next_row = len(col_a) + 1

    # Scriem STRICT în A, B, C
    worksheet.update(
        f"A{next_row}:C{next_row}",
        [[new_nr_comanda, new_nr_iesire, today_str]]
    )

    return new_nr_comanda, new_nr_iesire