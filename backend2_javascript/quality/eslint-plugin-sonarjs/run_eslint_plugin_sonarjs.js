export function run_eslint_plugin_sonarjs() {
  console.log("JavaScript Tool Trigger: eslint-plugin-sonarjs");
}
if (import.meta.url === `file://${process.argv[1]}`) run_eslint_plugin_sonarjs();
