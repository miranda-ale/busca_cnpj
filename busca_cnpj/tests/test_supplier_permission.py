# Copyright (c) 2026, StillPulse Tecnologia LTDA and contributors
# For license information, please see license.txt

import json
from unittest import mock

import frappe
from frappe.tests.utils import FrappeTestCase

from busca_cnpj import api

SUPPLIER = "BUSCA CNPJ PERMISSION TEST"
WRITER = "busca-cnpj-writer@example.com"
NO_ROLE = "busca-cnpj-no-role@example.com"
ENDPOINTS = (api.confirm_cnpj_data, api.confirmar_dados_cnpj)
DATA = json.dumps(
	{"razao_social": SUPPLIER, "cnpj_formatado": "00.000.000/0001-91", "nome_fantasia": "NEW TRADE NAME"}
)


def make_user(email, roles):
	if not frappe.db.exists("User", email):
		user = frappe.get_doc(
			{"doctype": "User", "email": email, "first_name": "Test", "send_welcome_email": 0}
		).insert(ignore_permissions=True)
		user.add_roles(*roles)


class TestSupplierWritePermission(FrappeTestCase):
	def setUp(self):
		make_user(WRITER, ["Purchase Master Manager"])
		make_user(NO_ROLE, [])
		if not frappe.db.exists("Supplier", SUPPLIER):
			frappe.get_doc(
				{"doctype": "Supplier", "supplier_name": SUPPLIER, "supplier_type": "Individual"}
			).insert(ignore_permissions=True)
		# the document name may come from a naming series, depending on the site settings
		self.supplier = frappe.db.get_value("Supplier", {"supplier_name": SUPPLIER})
		self.addCleanup(frappe.set_user, "Administrator")

	def _state(self):
		return frappe.db.get_value(
			"Supplier",
			self.supplier,
			["modified", "supplier_type", "tax_id", "custom_busca_cnpj_trade_name"],
			as_dict=True,
		)

	def test_user_without_role_is_refused_and_nothing_changes(self):
		before = self._state()
		for endpoint in ENDPOINTS:
			frappe.set_user(NO_ROLE)
			with mock.patch.object(api.requests, "get") as get, self.assertRaises(frappe.PermissionError):
				endpoint(self.supplier, DATA)
			get.assert_not_called()
			frappe.set_user("Administrator")
			self.assertEqual(self._state(), before)

	def test_missing_supplier_is_refused_like_a_forbidden_one(self):
		for user in (NO_ROLE, WRITER):
			frappe.set_user(user)
			for endpoint in ENDPOINTS:
				with self.assertRaises(frappe.PermissionError):
					endpoint("BUSCA CNPJ NO SUCH SUPPLIER", DATA)

	def test_user_with_write_permission_updates_the_supplier(self):
		for endpoint in ENDPOINTS:
			frappe.db.set_value("Supplier", self.supplier, "custom_busca_cnpj_trade_name", "")
			frappe.set_user(WRITER)
			result = endpoint(self.supplier, DATA)
			frappe.set_user("Administrator")
			self.assertEqual(
				frappe.db.get_value("Supplier", result["supplier"], "custom_busca_cnpj_trade_name"),
				"NEW TRADE NAME",
			)
