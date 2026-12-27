# test_consensusvaultx.py
"""
Tests for ConsensusVaultX module.
"""

import unittest
from consensusvaultx import ConsensusVaultX

class TestConsensusVaultX(unittest.TestCase):
    """Test cases for ConsensusVaultX class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ConsensusVaultX()
        self.assertIsInstance(instance, ConsensusVaultX)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ConsensusVaultX()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
