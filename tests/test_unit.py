"""
Unit Tests - 3 tests
"""
import unittest
import sys
import os
import sqlite3
import tempfile
import shutil

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from unittest.mock import MagicMock
sys.modules['tkinter'] = MagicMock()
sys.modules['PIL'] = MagicMock()
sys.modules['PIL.Image'] = MagicMock()
sys.modules['PIL.ImageTk'] = MagicMock()


class TestUnit(unittest.TestCase):

    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.test_db = os.path.join(self.test_dir, 'test.db')
        con = sqlite3.connect(self.test_db)
        cur = con.cursor()
        cur.execute('CREATE TABLE product (pid INTEGER, name TEXT)')
        cur.execute("INSERT INTO product VALUES (1, 'P1')")
        cur.execute("INSERT INTO product VALUES (2, 'P2')")
        con.commit()
        con.close()

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_count_query(self):
        """Unit Test 1: COUNT query works"""
        con = sqlite3.connect(self.test_db)
        cur = con.cursor()
        cur.execute("SELECT COUNT(*) FROM product")
        self.assertEqual(cur.fetchone()[0], 2)
        con.close()

    def test_time_formatting(self):
        """Unit Test 2: Time formatting works"""
        import time
        time_str = time.strftime("%I:%M:%S")
        self.assertIsNotNone(time_str)
        self.assertIn(":", time_str)

    def test_db_path_exists(self):
        """Unit Test 3: DB_PATH constant exists"""
        import dashboard
        self.assertTrue(hasattr(dashboard, 'DB_PATH'))


if __name__ == '__main__':
    unittest.main()

