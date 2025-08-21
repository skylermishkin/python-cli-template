import unittest
import os

from app.main import greetings


DATA_DIR = os.path.join(os.path.dirname(__file__), "static")


class TestMain(unittest.TestCase):
    def test_greetings(self):
        name = "Eman"
        result = greetings(name)
        assert name in result
