export function run_eslint_plugin_security() {
  console.log("JavaScript Tool Trigger: eslint-plugin-security");
}
if (import.meta.url === `file://${process.argv[1]}`) run_eslint_plugin_security();
