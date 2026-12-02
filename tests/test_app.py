"""
Tests to create/delete/finish a task.
"""

import pytest
from todo import app, db
from todo.api import get_tasks, create_task, delete_task, finish_task


@pytest.mark.parametrize("task_body", ["buy milk", 2])
def test_list_tasks(task_body):

    with app.app_context():
        db.drop_all()
        db.create_all()

        n = len(get_tasks())
        task = create_task(task_body)

        assert len(get_tasks()) == n + 1
        assert not task.done

        finish_task(task.id)
        assert task.done

        delete_task(task.id)
        assert len(get_tasks()) == n
