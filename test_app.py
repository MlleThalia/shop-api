import unittest

from app import route


class RouteTests(unittest.TestCase):
    def test_health(self):
        status, body = route("/health")
        self.assertEqual(status, 200)
        self.assertEqual(body["status"], "ok")

    def test_courses(self):
        status, body = route("/api/courses")
        self.assertIn("DevOps", body["courses"])

    def test_unknown_path(self):
        status, body = route("/nope")
        self.assertEqual(status, 404)


if __name__ == "__main__":
    unittest.main()
