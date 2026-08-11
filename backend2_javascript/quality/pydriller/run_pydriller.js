export function run_pydriller() {
  console.log("JavaScript Tool Trigger: pydriller");
}
if (import.meta.url === `file://${process.argv[1]}`) run_pydriller();
