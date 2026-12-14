'''
This will run the tests for all cases.
'''
import unittest
from tests import TestTaskService

suite = unittest.TestLoader().loadTestsFromTestCase(TestTaskService)
unittest.TextTestRunner().run(suite)
