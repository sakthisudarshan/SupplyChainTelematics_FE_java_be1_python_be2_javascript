export function run_lizard() {
  console.log("JavaScript Tool Trigger: lizard");
}
if (import.meta.url === `file://${process.argv[1]}`) run_lizard();
