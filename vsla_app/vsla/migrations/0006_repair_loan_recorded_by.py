from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


def add_recorded_by_if_missing(apps, schema_editor):
    """Repair older databases without re-adding an existing column."""
    Loan = apps.get_model("vsla", "Loan")
    connection = schema_editor.connection

    with connection.cursor() as cursor:
        columns = {
            column.name
            for column in connection.introspection.get_table_description(
                cursor, Loan._meta.db_table
            )
        }

    field = Loan._meta.get_field("recorded_by")
    if field.column not in columns:
        schema_editor.add_field(Loan, field)


class Migration(migrations.Migration):

    dependencies = [
        ("vsla", "0005_alter_loan_status_loanrepayment"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunPython(
                    add_recorded_by_if_missing,
                    migrations.RunPython.noop,
                ),
            ],
            state_operations=[],
        ),
    ]
