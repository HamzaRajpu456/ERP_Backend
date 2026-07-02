from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('projects_board', '0004_alter_ticket_status'),
    ]

    operations = [
        migrations.AlterField(
            model_name='boardcolumn',
            name='status',
            field=models.CharField(
                blank=True,
                choices=[
                    ('todo', 'TODO'),
                    ('in_progress', 'In Progress'),
                    ('blocked', 'Blocked'),
                    ('under_review', 'Under Review'),
                    ('ready_for_qa', 'Ready for QA'),
                    ('qa_in_progress', 'QA in Progress'),
                    ('ready_to_deploy', 'Ready to Deploy'),
                    ('deploy_to_production', 'Deploy to Production'),
                    ('done', 'Done'),
                ],
                max_length=30,
                null=True,
            ),
        ),

        migrations.AlterUniqueTogether(
            name='boardcolumn',
            unique_together={('board', 'status')},
        ),
    ]