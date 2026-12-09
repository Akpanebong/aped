from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("account", "0009_merge_0000_customuser_0008_staffprofile_groups"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[migrations.DeleteModel(name="LegacyStaffProfile")],
        ),
    ]
