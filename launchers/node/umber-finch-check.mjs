#!/usr/bin/env node
import { spawn } from "node:child_process";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, "../..");
const script = resolve(root, "umber_finch_check.py");
const isWindows = process.platform === "win32";
const configuredPython = process.env.PYTHON;
const candidates = configuredPython
  ? [[configuredPython, []]]
  : (isWindows ? [["py", ["-3"]], ["python", []]] : [["python3", []], ["python", []]]);

function runCandidate(executable, prefixArgs) {
  return new Promise((resolvePromise) => {
    const child = spawn(executable, [...prefixArgs, script, ...process.argv.slice(2)], {
      cwd: root, stdio: "inherit", shell: false
    });
    child.once("error", (error) => resolvePromise({ started: false, error }));
    child.once("exit", (code) => resolvePromise({ started: true, code: code === null ? 1 : code }));
  });
}
for (const [executable, prefixArgs] of candidates) {
  const result = await runCandidate(executable, prefixArgs);
  if (!result.started && result.error?.code === "ENOENT") continue;
  if (!result.started) {
    console.error("Could not start Python: " + result.error.message);
    process.exitCode = 1;
  } else {
    process.exitCode = result.code;
  }
  process.exit();
}
console.error("Python 3.9 or newer was not found. Set the PYTHON environment variable.");
process.exitCode = 127;
