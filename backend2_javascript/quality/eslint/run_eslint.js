export function run_eslint() {
  console.log("JavaScript Tool Trigger: eslint");
}
if (import.meta.url === `file://${process.argv[1]}`) run_eslint();
