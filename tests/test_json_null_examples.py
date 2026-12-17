from django.utils.safestring import SafeString

from cove_oc4ids.json_examples import format_json_null_examples


def test_first_examples_column_renders_json_null():
    validation_errors = [
        (
            '{"message": "not a string"}',
            [
                {"value": None, "path": "projects/0/description"},
                {"value": "", "path": "projects/0/title"},
                {"value": False, "path": "projects/0/active"},
                {"value": 0, "path": "projects/0/count"},
                {"path": "projects/0/id"},
            ],
        )
    ]

    format_json_null_examples(validation_errors)

    null_example = validation_errors[0][1][0]["value"]
    assert null_example == "<code>null</code>"
    assert isinstance(null_example, SafeString)
    assert validation_errors[0][1][1]["value"] == ""
    assert validation_errors[0][1][2]["value"] is False
    assert validation_errors[0][1][3]["value"] == 0
    assert "value" not in validation_errors[0][1][4]


def test_format_json_null_examples_accepts_mapping():
    validation_errors = {"err": [{"value": None, "path": "description"}]}

    format_json_null_examples(validation_errors)

    assert validation_errors["err"][0]["value"] == "<code>null</code>"
