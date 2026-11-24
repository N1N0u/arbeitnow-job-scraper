import re
import html


def clean_description(value):

    if not isinstance(value, str):
        return ""

    # Remove HTML tags
    value = re.sub(r"<[^>]+>", " ", value)

    # Decode HTML entities
    value = html.unescape(value)

    # Remove illegal XML characters
    value = re.sub(
        r"[\x00-\x08\x0B\x0C\x0E-\x1F]",
        "",
        value
    )

    # Normalize whitespace
    value = re.sub(r"\s+", " ", value).strip()

    # Excel maximum cell length
    return value[:32767]


def clean_excel_value(value):

    if value is None:
        return ""

    if isinstance(value, str):

        value = re.sub(
            r"[\x00-\x08\x0B\x0C\x0E-\x1F]",
            "",
            value
        )

        return value[:32767]

    return value