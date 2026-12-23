import unittest

from task_manager import MAX_TITLE_LENGTH, TaskManager


class AddTaskTests(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()

    def test_add_task(self):
        task = self.manager.add_task("  Read chapter 1 ")
        self.assertEqual(task, {"id": 1, "title": "Read chapter 1", "completed": False})
        self.assertEqual(self.manager.list_tasks(), [task])

    def test_empty_titles_are_rejected(self):
        for title in ("", "   "):
            with self.subTest(title=title), self.assertRaises(ValueError):
                self.manager.add_task(title)
        self.assertEqual(self.manager.list_tasks(), [])

    def test_long_title_is_rejected(self):
        with self.assertRaises(ValueError):
            self.manager.add_task("a" * (MAX_TITLE_LENGTH + 1))


class CompleteTaskTests(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()
        self.manager.add_task("Read chapter 1")
        self.manager.add_task("Finish lab report")

    def test_complete_task(self):
        self.manager.complete_task(2)
        self.assertFalse(self.manager.find_task(1)["completed"])
        self.assertTrue(self.manager.find_task(2)["completed"])

    def test_unknown_id_is_rejected(self):
        with self.assertRaises(ValueError):
            self.manager.complete_task(99)

    def test_completing_twice_is_rejected(self):
        self.manager.complete_task(1)
        with self.assertRaises(ValueError):
            self.manager.complete_task(1)


class DeleteTaskTests(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()
        for title in ("Read chapter 1", "Finish lab report", "Revise for quiz"):
            self.manager.add_task(title)

    def test_delete_task(self):
        self.manager.delete_task(2)
        self.assertEqual([task["id"] for task in self.manager.list_tasks()], [1, 3])

    def test_unknown_id_is_rejected(self):
        with self.assertRaises(ValueError):
            self.manager.delete_task(99)
        self.assertEqual(len(self.manager.list_tasks()), 3)

    def test_ids_stay_unique_after_deleting(self):
        self.manager.delete_task(1)
        self.manager.add_task("Email supervisor")
        ids = [task["id"] for task in self.manager.list_tasks()]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()
