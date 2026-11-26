# Generated manually

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('netbox_ddns', '0015_server_protocol'),
    ]

    operations = [
        migrations.AddField(
            model_name='zone',
            name='skip_delegation_check',
            field=models.BooleanField(
                default=False,
                help_text="This zone's server is authoritative even though the parent zone has not "
                          "delegated it (no NS record). Skip the SOA/delegation check and always "
                          "send DNS updates to this zone's server.",
                verbose_name='skip delegation check',
            ),
        ),
        migrations.AddField(
            model_name='reversezone',
            name='skip_delegation_check',
            field=models.BooleanField(
                default=False,
                help_text="This zone's server is authoritative even though the parent zone has not "
                          "delegated it (no NS record). Skip the SOA/delegation check and always "
                          "send DNS updates to this zone's server.",
                verbose_name='skip delegation check',
            ),
        ),
    ]
