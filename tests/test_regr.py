"""
Regression Tests - 2 tests
"""
import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from unittest.mock import MagicMock
sys.modules['tkinter'] = MagicMock()
sys.modules['tkinter.ttk'] = MagicMock()
sys.modules['PIL'] = MagicMock()
sys.modules['PIL.Image'] = MagicMock()
sys.modules['PIL.ImageTk'] = MagicMock()


class TestRegression(unittest.TestCase):

    def test_no_typo_in_variable_name(self):
        """Regression Test 1: bill_list variable (not blll_list typo)"""
        import sales
        import inspect
        source = inspect.getsource(sales.salesClass.__init__)

        self.assertIn('self.bill_list', source)
        self.assertNotIn('self.blll_list', source)

    def test_db_path_constant(self):
        """Regression Test 2: All modules have DB_PATH constant"""
        modules_to_check = ['dashboard', 'employee', 'supplier', 'product', 'category']

        for name in modules_to_check:
            mod = __import__(name)
            self.assertTrue(hasattr(mod, 'DB_PATH'),
                          f"{name} module missing DB_PATH constant")
            self.assertIn('ims.db', mod.DB_PATH,
                         f"{name} DB_PATH should contain ims.db")


if __name__ == '__main__':
    unittest.main()

