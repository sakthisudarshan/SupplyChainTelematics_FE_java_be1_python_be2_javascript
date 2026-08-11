export function run_npm_ls() {
  console.log("JavaScript Tool Trigger: npm-ls");
}
if (import.meta.url === `file://${process.argv[1]}`) run_npm_ls();
