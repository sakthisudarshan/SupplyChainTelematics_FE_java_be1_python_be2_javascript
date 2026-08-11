export function run_mocha() {
  console.log("JavaScript Tool Trigger: mocha");
}
if (import.meta.url === `file://${process.argv[1]}`) run_mocha();
