import os
from docx import Document
from datetime import datetime


def replace_text(doc, replacements):
    for paragraph in doc.paragraphs:
        for key, value in replacements.items():
            if key in paragraph.text:
                for run in paragraph.runs:
                    if key in run.text:
                        run.text = run.text.replace(key, value)


def generate_comanda_word(comanda):

    template_path = "C:/transport_app/import_app/word_template/comanda_template.docx"

    output_path = f"C:/transport_app/comanda_{comanda.numar_iesire}.docx"

    doc = Document(template_path)

    today = datetime.today().strftime("%d.%m.%Y")

    replacements = {

         "{{transportator}}": comanda.transportator.nume,

        "{{numar_comanda}}": f"{comanda.numar_iesire}-{comanda.numar_comanda}/{today}",

        "{{adresa_incarcare}}": comanda.adresa_incarcare or "",

        "{{client}}": comanda.client or "",

        "{{adresa_strada}}": comanda.adresa_strada or "",

        "{{adresa_localitate}}": comanda.adresa_localitate or "",

        "{{adresa_judet}}": comanda.adresa_judet or "",

        "{{referinta}}": comanda.referinta or "",

        "{{data_incarcare}}": str(comanda.data_incarcare or ""),

        "{{data_descarcare}}": str(comanda.data_descarcare or ""),

        "{{tarif}}": f"{comanda.tarif} RON + TVA" if comanda.tarif else ""

       
    }

    replace_text(doc, replacements)

    doc.save(output_path)

    return output_path