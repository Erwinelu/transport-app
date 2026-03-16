import re


def parse_address(receiver, unloading_address):

    text = unloading_address.replace("\n", " ").strip()

    # eliminam Romania / Rumunija
    text = re.sub(r"Rumunija|Romania", "", text, flags=re.IGNORECASE)

    # CLIENT
    if receiver and "rumunija" not in receiver.lower():
        client = receiver.replace("Rumunija", "").strip()
    else:
        client = text.split(",")[0].strip()

    # STRADA
    street = ""

    street_match = re.search(
        r"(Street|Str\.?|Strada|Bulevardul|Bd\.?|Road|Aleea|Soseaua)\s+([A-Za-z0-9\s\-]+)",
        text,
        re.IGNORECASE
    )

    if street_match:
        street = "Str. " + street_match.group(2).strip()

    # NUMAR
    nr_match = re.search(r"(Nr\.?|No\.?|number)?\s*(\d+[A-Za-z]?)", text)

    nr = ""
    if nr_match:
        nr = "Nr. " + nr_match.group(2)

    # LOCALITATE
    city_match = re.search(
        r"(Bucuresti|Cluj|Bacau|Pitesti|Constanta|Ilfov|Arad|Timisoara|Oradea|Iasi)",
        text,
        re.IGNORECASE
    )

    city = ""
    if city_match:
        city = city_match.group(1)

    # JUDET
    county_match = re.search(
        r"(Ilfov|Cluj|Bacau|Arges|Valcea|Dolj|Bihor|Iasi)",
        text,
        re.IGNORECASE
    )

    county = ""
    if county_match:
        county = county_match.group(1)

    return {
        "client": client,
        "street": street,
        "number": nr,
        "city": city,
        "county": county
    }

import re


def extract_contact(text):

    phone_match = re.search(r"(\+40\d{9}|0040\d{9})", text)

    if not phone_match:
        return None, None

    phone = phone_match.group(1)

    # cautam numele dupa telefon
    after_phone = text[phone_match.end():]

    name_match = re.search(r"([A-Z][a-z]+)", after_phone)

    person = None
    if name_match:
        person = name_match.group(1)

    return phone, person