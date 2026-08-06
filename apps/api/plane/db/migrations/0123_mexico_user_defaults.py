# Copyright (c) 2023-present Plane Software, Inc. and contributors
# SPDX-License-Identifier: AGPL-3.0-only

from django.db import migrations


DEFAULT_LANGUAGE = "es"
DEFAULT_TIMEZONE = "America/Mexico_City"


def migrate_user_defaults(apps, schema_editor):
    User = apps.get_model("db", "User")
    Profile = apps.get_model("db", "Profile")

    User.objects.filter(user_timezone__in=["", "UTC"]).update(user_timezone=DEFAULT_TIMEZONE)
    Profile.objects.filter(language__in=["", "en"]).update(language=DEFAULT_LANGUAGE)


class Migration(migrations.Migration):
    dependencies = [("db", "0122_alter_draftissue_assignees_alter_issue_assignees_and_more")]

    operations = [migrations.RunPython(migrate_user_defaults, migrations.RunPython.noop)]
