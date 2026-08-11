export function run_stryker_js() {
  console.log("JavaScript Tool Trigger: stryker-js");
}
if (import.meta.url === `file://${process.argv[1]}`) run_stryker_js();
