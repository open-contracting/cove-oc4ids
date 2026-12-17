from django.utils.html import format_html


def format_json_null_examples(validation_errors):
    """Replace JSON null examples with code-formatted null before display."""
    if not validation_errors:
        return
    rows = validation_errors.items() if isinstance(validation_errors, dict) else validation_errors
    for _error_json, examples in rows:
        for example in examples or ():
            if isinstance(example, dict) and "value" in example and example["value"] is None:
                example["value"] = format_html("<code>{}</code>", "null")
