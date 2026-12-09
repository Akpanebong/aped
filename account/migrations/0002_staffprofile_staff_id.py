from django.db import migrations, models
from django.utils import timezone


def add_staff_id_column_if_missing(apps, schema_editor):
    StaffProfile = apps.get_model("account", "StaffProfile")
    table_name = StaffProfile._meta.db_table
    columns = {
        column.name
        for column in schema_editor.connection.introspection.get_table_description(
            schema_editor.connection.cursor(), table_name
        )
    }
    if "staff_id" in columns:
        return

    field = models.CharField(
        blank=True,
        editable=False,
        max_length=20,
        null=True,
    )
    field.set_attributes_from_name("staff_id")
    schema_editor.add_field(StaffProfile, field)


def populate_staff_ids(apps, schema_editor):
    StaffProfile = apps.get_model("account", "StaffProfile")
    year = timezone.localdate().strftime("%y")
    for user in StaffProfile.objects.all():
        user.staff_id = f"APED-{year}-{user.pk:04d}"
        user.save(update_fields=["staff_id"])


class Migration(migrations.Migration):
    dependencies = [("account", "0001_initial")]
    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[migrations.RunPython(add_staff_id_column_if_missing, migrations.RunPython.noop)],
            state_operations=[
                migrations.AddField(
                    model_name="staffprofile",
                    name="staff_id",
                    field=models.CharField(blank=True, editable=False, max_length=20, null=True),
                ),
            ],
        ),
        migrations.RunPython(populate_staff_ids, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="staffprofile",
            name="staff_id",
            field=models.CharField(blank=True, editable=False, max_length=20, unique=True),
        ),
    ]
