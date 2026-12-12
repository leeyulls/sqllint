import unittest
from sqllint import format_sql

class TestSqlLint(unittest.TestCase):
    def test_formats_keywords(self):
        res = format_sql("select id from users where id = 1")
        self.assertTrue(res.startswith("SELECT id\nFROM users\nWHERE id = 1"))

if __name__ == "__main__":
    unittest.main()
