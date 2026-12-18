from django.contrib.auth.management import create_permissions
from django.db import migrations

# Tutors are the people in this group: it holds what the course-building screens ask for. An administrator adds a
# tutor in Django admin (Users → the person → Groups → Instructors).
MODELS = ('course', 'module', 'content', 'text', 'video', 'image', 'file')


def add_group(apps, schema_editor):
    for config in apps.get_app_configs():
        config.models_module = True
        create_permissions(config, verbosity=0)
        config.models_module = None
    Group = apps.get_model('auth', 'Group')
    Permission = apps.get_model('auth', 'Permission')
    group, _ = Group.objects.get_or_create(name='Instructors')
    group.permissions.add(*Permission.objects.filter(content_type__app_label='course', content_type__model__in=MODELS))


def remove_group(apps, schema_editor):
    apps.get_model('auth', 'Group').objects.filter(name='Instructors').delete()


class Migration(migrations.Migration):
    dependencies = [
        ('course', '0001_initial'),
        ('auth', '0012_alter_user_first_name_max_length'),
        ('contenttypes', '0002_remove_content_type_name'),
    ]
    operations = [migrations.RunPython(add_group, remove_group)]
