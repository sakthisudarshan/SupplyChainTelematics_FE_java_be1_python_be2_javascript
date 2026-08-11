export function run_jscpd() {
  console.log("JavaScript Tool Trigger: jscpd");
}
if (import.meta.url === `file://${process.argv[1]}`) run_jscpd();
