
from django.db import migrations, models
from django.utils import timezone


def ensure_staff_id_column(apps, schema_editor):
    """
    Add staff_id only when it does not already exist.
    Other staff columns already exist in the deployed database.
    """
    table = "auth_user"

    with schema_editor.connection.cursor() as cursor:
        columns = {
            column.name
            for column in schema_editor.connection.introspection.get_table_description(
                cursor, table
            )
        }

    if "staff_id" not in columns:
        schema_editor.execute(
            'ALTER TABLE "auth_user" ADD COLUMN "staff_id" varchar(20)'
        )


def populate_staff_ids(apps, schema_editor):
    StaffProfile = apps.get_model("account", "StaffProfile")
    year = timezone.localdate().strftime("%y")

    for user in StaffProfile.objects.using(
        schema_editor.connection.alias
    ).filter(staff_id__isnull=True).order_by("pk").iterator():
        user.staff_id = f"APED-{year}-{user.pk:04d}"
        user.save(update_fields=["staff_id"])


class Migration(migrations.Migration):

    dependencies = [
        ("account", "0013_alter_staffprofile_staff_id"),
    ]

    operations = [

        migrations.AlterModelOptions(
            name="staffprofile",
            options={
                "ordering": ["last_name", "first_name", "username"],
            },
        ),

        # Reconcile the physical database without adding
        # columns that already exist.
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunPython(
                    ensure_staff_id_column,
                    migrations.RunPython.noop,
                ),
            ],
            state_operations=[
                migrations.AddField(
                    model_name="staffprofile",
                    name="department",
                    field=models.CharField(
                        blank=True,
                        max_length=160,
                    ),
                ),
                migrations.AddField(
                    model_name="staffprofile",
                    name="job_title",
                    field=models.CharField(
                        blank=True,
                        max_length=160,
                    ),
                ),
                migrations.AddField(
                    model_name="staffprofile",
                    name="location",
                    field=models.CharField(
                        blank=True,
                        max_length=160,
                    ),
                ),
                migrations.AddField(
                    model_name="staffprofile",
                    name="phone",
                    field=models.CharField(
                        blank=True,
                        max_length=40,
                    ),
                ),
                migrations.AddField(
                    model_name="staffprofile",
                    name="role",
                    field=models.CharField(
                        choices=[
                            ("system_admin", "System Administrator"),
                            ("programme_manager", "Programme Manager"),
                            ("data_entry", "Data Entry Officer"),
                            ("read_only", "Read Only"),
                        ],
                        default="read_only",
                        max_length=30,
                    ),
                ),
                migrations.AddField(
                    model_name="staffprofile",
                    name="staff_id",
                    field=models.CharField(
                        blank=True,
                        editable=False,
                        max_length=20,
                        null=True,
                    ),
                ),
            ],
        ),

        migrations.RunPython(
            populate_staff_ids,
            migrations.RunPython.noop,
        ),

        migrations.AlterField(
            model_name="staffprofile",
            name="staff_id",
            field=models.CharField(
                blank=True,
                editable=False,
                max_length=20,
                unique=True,
            ),
        ),
    ]
