from django.db import migrations, models
import django.db.models.deletion


def add_monitoring_links_if_missing(apps, schema_editor):
    MonitoringRecord = apps.get_model("monitoring", "MonitoringRecord")
    connection = schema_editor.connection
    columns = {
        column.name
        for column in connection.introspection.get_table_description(
            connection.cursor(), MonitoringRecord._meta.db_table
        )
    }
    for field_name in ("activity", "project"):
        field = MonitoringRecord._meta.get_field(field_name)
        if field.column not in columns:
            schema_editor.add_field(MonitoringRecord, field)


class Migration(migrations.Migration):
    dependencies = [('core', '0001_initial'), ('monitoring', '0003_deactivate_attendance_form')]
    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunPython(add_monitoring_links_if_missing, migrations.RunPython.noop),
            ],
            state_operations=[
                migrations.AddField(
            model_name='monitoringrecord',
            name='activity',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='monitoring_records', to='core.activity'),
                ),
                migrations.AddField(
            model_name='monitoringrecord',
            name='project',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='monitoring_records', to='core.project'),
                ),
            ],
        ),
    ]
