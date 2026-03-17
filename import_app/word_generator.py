def replace_text(doc, replacements):
    for paragraph in doc.paragraphs:
        for placeholder, replacement in replacements.items():
            if placeholder in paragraph.text:
                paragraph.text = paragraph.text.replace(placeholder, replacement)
    # Handle text that might have been split across multiple paragraphs
    for i in range(len(doc.paragraphs) - 1):
        combined_text = doc.paragraphs[i].text + ' ' + doc.paragraphs[i + 1].text
        for placeholder, replacement in replacements.items():
            if placeholder in combined_text:
                combined_text = combined_text.replace(placeholder, replacement)
                doc.paragraphs[i].text = combined_text.split(' ')[0]  # Update the first paragraph
                doc.paragraphs[i + 1].text = ' '.join(combined_text.split(' ')[1:])  # Update the next paragraph
