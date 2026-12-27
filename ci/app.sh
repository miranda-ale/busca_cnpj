# shellcheck shell=bash disable=SC2034
# What is specific to busca_cnpj in the CI. Read by ci/ci.sh; do not run it directly.
APP="busca_cnpj"
FRAPPE_REF="version-15"

# Apps installed on the bench before this one, in order: name, repository, ref ("private": downloaded beforehand).
BENCH_APPS=(
	"erpnext frappe/erpnext version-15"
)

server_site() {
	step "Install the apps"
	bench --site "$SITE" install-app erpnext
	bench --site "$SITE" install-app busca_cnpj
	step "Build the assets"
	bench build
	bench --site "$SITE" set-config allow_tests true
}
