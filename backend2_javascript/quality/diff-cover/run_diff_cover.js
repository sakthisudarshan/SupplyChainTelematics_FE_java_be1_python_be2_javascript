export function run_diff_cover() {
  console.log("JavaScript Tool Trigger: diff-cover");
}
if (import.meta.url === `file://${process.argv[1]}`) run_diff_cover();
