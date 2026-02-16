from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("campus", "0001_initial"),
    ]

    operations = [
        migrations.AddConstraint(
            model_name="attendance",
            constraint=models.UniqueConstraint(fields=("enrollment", "session_date"), name="unique_attendance_session"),
        ),
        migrations.AddConstraint(
            model_name="feerecord",
            constraint=models.UniqueConstraint(fields=("student", "month"), name="unique_student_fee_month"),
        ),
        migrations.AlterModelOptions(
            name="announcement",
            options={"ordering": ["-created_at"]},
        ),
        migrations.AlterModelOptions(
            name="course",
            options={"ordering": ["code"]},
        ),
        migrations.AlterModelOptions(
            name="enrollment",
            options={"ordering": ["semester", "course__code"]},
        ),
        migrations.AlterModelOptions(
            name="message",
            options={"ordering": ["-sent_at"]},
        ),
        migrations.AlterModelOptions(
            name="scholarship",
            options={"ordering": ["-approved", "title"]},
        ),
        migrations.AlterModelOptions(
            name="attendance",
            options={"ordering": ["-session_date"]},
        ),
        migrations.AlterField(
            model_name="scholarship",
            name="percentage",
            field=models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(100)]),
        ),
    ]
