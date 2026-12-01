from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("democracy", "0069_alter_sectionimage_image"),
    ]

    operations = [
        migrations.AddField(
            model_name="sectioncomment",
            name="cascade_deleted_relations",
            field=models.JSONField(editable=False, null=True),
        ),
    ]
