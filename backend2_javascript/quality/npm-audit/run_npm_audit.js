export function run_npm_audit() {
  console.log("JavaScript Tool Trigger: npm-audit");
}
if (import.meta.url === `file://${process.argv[1]}`) run_npm_audit();
