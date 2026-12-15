from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("realty", "0052_sitesetting_maps_iframe"),
    ]

    operations = [
        migrations.AlterField(
            model_name="companypage",
            name="about_hero_subtitle",
            field=models.TextField(
                blank=True,
                default="Building a more informed, transparent and trusted real estate ecosystem for India.",
                help_text="Shown under the About headline. No character limit. A blank line starts a new paragraph.",
            ),
        ),
    ]
