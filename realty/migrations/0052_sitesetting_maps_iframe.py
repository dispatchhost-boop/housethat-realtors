from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("realty", "0051_sitesection_body_500"),
    ]

    operations = [
        migrations.AlterField(
            model_name="sitesetting",
            name="maps_embed_url",
            field=models.TextField(
                blank=True,
                help_text="Paste a Google Maps iframe (Share → Embed a map) or the https embed URL. Leave blank to show the empty map panel.",
            ),
        ),
    ]
