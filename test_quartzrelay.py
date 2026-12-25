# test_quartzrelay.py
"""
Tests for QuartzRelay module.
"""

import unittest
from quartzrelay import QuartzRelay

class TestQuartzRelay(unittest.TestCase):
    """Test cases for QuartzRelay class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = QuartzRelay()
        self.assertIsInstance(instance, QuartzRelay)
        
    def test_run_method(self):
        """Test the run method."""
        instance = QuartzRelay()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
