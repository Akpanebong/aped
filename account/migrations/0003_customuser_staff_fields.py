from django.db import migrations, models


def copy_staff_profiles(apps, schema_editor):
    StaffProfile = apps.get_model("account", "StaffProfile")
    try:
        LegacyStaffProfile = apps.get_model("account", "LegacyStaffProfile")
    except LookupError:
        # Some deployed databases already passed the legacy-profile state.
        # The fields added by this migration still need their normal defaults,
        # but there is no legacy table to copy from.
        LegacyStaffProfile = None

    profile_fields = ["role", "job_title", "department", "phone", "location"]
    if LegacyStaffProfile is not None:
        for profile in LegacyStaffProfile.objects.all():
            try:
                user = StaffProfile.objects.get(pk=profile.user_id)
            except StaffProfile.DoesNotExist:
                continue
            for field in profile_fields:
                setattr(user, field, getattr(profile, field))
            user.save(update_fields=profile_fields)


class Migration(migrations.Migration):
    dependencies = [("account", "0002_staffprofile_staff_id")]

    operations = [
        migrations.AddField(
            model_name="staffprofile",
            name="role",
            field=models.CharField(choices=[("system_admin", "System Administrator"), ("programme_manager", "Programme Manager"), ("data_entry", "Data Entry Officer"), ("read_only", "Read Only")], default="read_only", max_length=30),
        ),
        migrations.AddField(model_name="staffprofile", name="job_title", field=models.CharField(blank=True, max_length=160)),
        migrations.AddField(model_name="staffprofile", name="department", field=models.CharField(blank=True, max_length=160)),
        migrations.AddField(model_name="staffprofile", name="phone", field=models.CharField(blank=True, max_length=40)),
        migrations.AddField(model_name="staffprofile", name="location", field=models.CharField(blank=True, max_length=160)),
        migrations.RunPython(copy_staff_profiles, migrations.RunPython.noop),
        migrations.DeleteModel(name="LegacyStaffProfile"),
    ]
