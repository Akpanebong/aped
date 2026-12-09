from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("account", "0009_merge_0000_customuser_0008_staffprofile_groups"),
    ]

    operations = [
        # The legacy model has already been removed from the deployed
        # migration state. Keep this migration as a harmless marker so those
        # databases can advance past the earlier compatibility migration.
    ]
