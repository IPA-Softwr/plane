# Copyright (c) 2023-present Plane Software, Inc. and contributors
# SPDX-License-Identifier: AGPL-3.0-only

import pytz

from django.db import migrations, models


DEFAULT_LANGUAGE = "es"
DEFAULT_TIMEZONE = "America/Mexico_City"


def migrate_user_defaults(apps, schema_editor):
    User = apps.get_model("db", "User")
    Profile = apps.get_model("db", "Profile")

    User.objects.filter(user_timezone__in=["", "UTC"]).update(user_timezone=DEFAULT_TIMEZONE)
    Profile.objects.filter(language__in=["", "en"]).update(language=DEFAULT_LANGUAGE)


class Migration(migrations.Migration):
    dependencies = [("db", "0122_alter_draftissue_assignees_alter_issue_assignees_and_more")]

    operations = [
        migrations.AlterField(
            model_name="user",
            name="user_timezone",
            field=models.CharField(
                choices=tuple(zip(pytz.common_timezones, pytz.common_timezones)),
                default=DEFAULT_TIMEZONE,
                max_length=255,
            ),
        ),
        migrations.AlterField(
            model_name="profile",
            name="language",
            field=models.CharField(default=DEFAULT_LANGUAGE, max_length=255),
        ),
        migrations.RunPython(migrate_user_defaults, migrations.RunPython.noop),
    ]
