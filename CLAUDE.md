# busca_cnpj

**Before any change, in every session, read
[pulse_platform/docs/START-HERE.md](https://github.com/still-pulse/pulse_platform/blob/develop/docs/START-HERE.md)
from the remote `develop`.** Without access to `still-pulse/pulse_platform`, stop and tell the owner. How to read it and the
rest of the workflow: `AGENTS.md`.

## Dependencies

- `required_apps = ["frappe/frappe@version-15", "frappe/erpnext@version-15"]`. It is consumed by
  `integracoes_customizadas` (Legal module and Bionexo import), which declares it in `required_apps`; changes to
  `busca_cnpj.cnpj` and `busca_cnpj.api` affect that app. Strong and weak dependencies are listed in
  [docs/dependencies.md](docs/dependencies.md).
- The Portuguese function names (`buscar_cnpj`, `confirmar_dados_cnpj`, `formatar_cnpj`, `normalizar_cnpj`,
  `validar_cnpj`, `validar_cpf`, `validar_tax_id`) remain as deprecated aliases for external consumers. Do not remove
  them before `integracoes_customizadas` migrates to the English names.
- There are no patches. Tests live in `busca_cnpj/tests/` (`test_cnpj.py`).
