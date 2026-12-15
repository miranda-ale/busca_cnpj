"""Remove the Supplier "Dados Cadastrais" tab and its inner section (v3.0.0/v3.1.0, unreleased layout).

Registry data now sits in one collapsible section (`cnae_section`) of the "Detalhes" tab. The obsolete Custom Fields
are deleted and dropped from a customized `field_order`; `after_migrate` then places the remaining fields. Idempotent.
"""

import json

import frappe

OBSOLETE = ("custom_busca_cnpj_registry_tab", "custom_busca_cnpj_registry_section")


def execute():
	for fieldname in OBSOLETE:
		name = frappe.db.get_value("Custom Field", {"dt": "Supplier", "fieldname": fieldname})
		if name:
			frappe.delete_doc("Custom Field", name, ignore_permissions=True)

	setter = frappe.db.get_value(
		"Property Setter",
		{"doc_type": "Supplier", "doctype_or_field": "DocType", "property": "field_order"},
		["name", "value"],
		as_dict=True,
	)
	if setter and setter.value:
		order = json.loads(setter.value)
		cleaned = [f for f in order if f not in OBSOLETE]
		if cleaned != order:
			frappe.db.set_value("Property Setter", setter.name, "value", json.dumps(cleaned))
