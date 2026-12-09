from django.db import migrations, models
from django.utils import timezone


def populate_staff_ids(apps, schema_editor):
    StaffProfile = apps.get_model("account", "StaffProfile")
    year = timezone.localdate().strftime("%y")
    for user in StaffProfile.objects.all():
        user.staff_id = f"APED-{year}-{user.pk:04d}"
        user.save(update_fields=["staff_id"])


class Migration(migrations.Migration):
    dependencies = [("account", "0001_initial")]
    operations = [
        migrations.AddField(
            model_name="staffprofile",
            name="staff_id",
            # Existing auth_user rows may all receive the same empty value
            # while SQLite rebuilds the table. Add the nullable column first,
            # populate it, then create the unique constraint below.
            field=models.CharField(blank=True, editable=False, max_length=20, null=True),
        ),
        migrations.RunPython(populate_staff_ids, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="staffprofile",
            name="staff_id",
            field=models.CharField(blank=True, editable=False, max_length=20, unique=True),
        ),
    ]
