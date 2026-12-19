#!/usr/bin/env node
// Runs one group of checks, or every group, in the order tools/check_groups.json lists them.
// Each step is an npm script, so the command and the tool versions come from the same
// package.json the CI job installs. The list lives in one place so the local command and the CI
// jobs cannot drift apart: CI runs one group per job, and `npm run check` runs them all, in the
// same order, from the same file.
//   node tools/run_group.js all     every group, in order (what npm run check runs)
//   node tools/run_group.js page    one group
const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");

const ROOT = path.join(__dirname, "..");
const CONFIG = path.join(__dirname, "check_groups.json");

/**
 * The steps to run for a group name, or every step for "all".
 * @param {{groups: Record<string, string[]>}} config
 * @param {string} name
 * @returns {string[]}
 */
function stepsFor(config, name) {
  if (name === "all") return Object.values(config.groups).flat();
  const steps = config.groups[name];
  if (!steps) {
    throw new Error(
      "run_group: no group named " +
        name +
        ". Groups: all, " +
        Object.keys(config.groups).join(", "),
    );
  }
  return steps;
}

/**
 * @param {string} name
 * @param {{config?: {groups: Record<string, string[]>}, run?: (step: string) => number}} [opts]
 * @returns {number} 0 when every step passed, the failing step's exit code otherwise
 */
function main(name, opts = {}) {
  const o = {
    config: JSON.parse(fs.readFileSync(CONFIG, "utf8")),
    run: (step) =>
      spawnSync("npm", ["run", "--silent", step], {
        stdio: "inherit",
        cwd: ROOT,
      }).status === 0
        ? 0
        : 1,
    ...opts,
  };
  for (const step of stepsFor(o.config, name)) {
    console.log("== " + step);
    const code = o.run(step);
    if (code !== 0) return code;
  }
  console.log("all checks passed");
  return 0;
}

if (require.main === module) process.exitCode = main(process.argv[2] || "all");

module.exports = { stepsFor, main };
