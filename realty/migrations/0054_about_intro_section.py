from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("realty", "0053_about_intro_unlimited"),
    ]

    operations = [
        migrations.AddField(
            model_name="companypage",
            name="about_hero_keywords",
            field=models.TextField(
                blank=True,
                help_text="Highlight keywords under the About banner headline. One keyword per line.",
            ),
        ),
        migrations.AddField(
            model_name="companypage",
            name="about_intro_heading",
            field=models.CharField(blank=True, default="About Us", max_length=120),
        ),
        migrations.AddField(
            model_name="companypage",
            name="about_intro_image",
            field=models.ImageField(blank=True, upload_to="company/"),
        ),
        migrations.AlterField(
            model_name="companypage",
            name="about_hero_subtitle",
            field=models.TextField(
                blank=True,
                default="Building a more informed, transparent and trusted real estate ecosystem for India.",
                help_text="About copy on the left, above Who We Are. No character limit. A blank line starts a new paragraph.",
            ),
        ),
    ]
