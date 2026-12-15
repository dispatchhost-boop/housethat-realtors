from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("realty", "0054_about_intro_section"),
    ]

    operations = [
        migrations.AddField(
            model_name="location",
            name="maps_embed_url",
            field=models.TextField(
                blank=True,
                help_text="Google Maps embed URL or full iframe HTML. The pin is read from this when you save.",
            ),
        ),
    ]
