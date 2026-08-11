export function run_nyc() {
  console.log("JavaScript Tool Trigger: nyc");
}
if (import.meta.url === `file://${process.argv[1]}`) run_nyc();
