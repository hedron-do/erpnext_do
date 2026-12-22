from unittest import TestCase

from erpnext_do.erpnext_do.utils.dominican import is_possible_rnc, normalize_rnc


class TestDominicanIdentifiers(TestCase):
	def test_normalizes_rnc(self):
		self.assertEqual(normalize_rnc(" 1-23-45678-9 "), "123456789")

	def test_accepts_only_common_lengths(self):
		self.assertTrue(is_possible_rnc("123-45678-9"))
		self.assertFalse(is_possible_rnc("123"))
