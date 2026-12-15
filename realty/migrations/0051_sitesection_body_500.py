from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("realty", "0050_project_slug_full_title"),
    ]

    operations = [
        migrations.AlterField(
            model_name="sitesection",
            name="body",
            field=models.CharField(blank=True, max_length=500),
        ),
    ]
