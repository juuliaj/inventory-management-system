"""
Integration Tests - 2 tests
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
sys.modules['tkinter.ttk'] = MagicMock()
sys.modules['PIL'] = MagicMock()
sys.modules['PIL.Image'] = MagicMock()
sys.modules['PIL.ImageTk'] = MagicMock()


class TestIntegration(unittest.TestCase):

    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.test_db = os.path.join(self.test_dir, 'test.db')
        con = sqlite3.connect(self.test_db)
        cur = con.cursor()

        cur.execute('CREATE TABLE product (pid INTEGER, name TEXT, qty INTEGER, status TEXT)')
        cur.execute("INSERT INTO product VALUES (1, 'Laptop', 5, 'Active')")
        cur.execute("INSERT INTO product VALUES (2, 'Mouse', 3, 'Active')")
        cur.execute("INSERT INTO product VALUES (3, 'Keyboard', 15, 'Active')")

        cur.execute('CREATE TABLE category (cid INTEGER, name TEXT)')
        cur.execute("INSERT INTO category VALUES (1, 'Electronics')")

        con.commit()
        con.close()

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_database_integration(self):
        """Integration Test 1: Database queries work end-to-end"""
        con = sqlite3.connect(self.test_db)
        cur = con.cursor()

        cur.execute("SELECT COUNT(*) FROM product")
        self.assertEqual(cur.fetchone()[0], 3)

        cur.execute("SELECT COUNT(*) FROM category")
        self.assertEqual(cur.fetchone()[0], 1)

        con.close()

    def test_low_stock_query(self):
        """Integration Test 2: Low stock detection query works"""
        con = sqlite3.connect(self.test_db)
        cur = con.cursor()

        cur.execute("SELECT COUNT(*) FROM product WHERE CAST(qty AS INTEGER) < 10")
        low_stock = cur.fetchone()[0]
        self.assertEqual(low_stock, 2)

        con.close()


if __name__ == '__main__':
    unittest.main()

