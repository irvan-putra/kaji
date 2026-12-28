#!/usr/bin/env node
// Property-based testing of the site: bombadil drives it in a real browser, taking random
// actions, and fails when a page throws, rejects a promise nobody handles, logs an error or
// answers 4xx or 5xx. Nothing here describes a particular page: the defaults are the test.
//
// It asks the question the other checks cannot. html-validate parses these pages, their links
// resolve, axe passes and their titles are read, and none of that notices a page whose own script
// throws on load. The three pages in 7501e8a were found exactly this way, in 35 seconds, with no
// specification written for them.
//
// The site is static, so it is served by the same server the accessibility check uses, at the URL
// each page has on Pages, and the browser stays on this machine: this never contacts the
// published site, because a check that does is an external-site check.
//
//   node tools/bombadil_check.js                       sixty seconds of exploration
//   node tools/bombadil_check.js --seconds 20          a shorter run
//   node tools/bombadil_check.js --serve --port 4321   only serve the site, to replay a trace
//
// Exit 0 when nothing was violated, 1 when a property was or the check could not run. A violation
// keeps the trace it found and prints the command that replays it.
const fs = require("fs"),
  path = require("path"),
  { spawn, spawnSync } = require("child_process"),
  { pages, server } = require("./a11y_check.js");

const ROOT = path.join(__dirname, "..");
const BIN = path.join(ROOT, ".tools", "bin", "bombadil");
const TRACE = path.join(ROOT, ".tools", "bombadil", "trace.bin");
const DEFAULT_SECONDS = 60;
// How long after bombadil's own time limit the check stops waiting for it. Bombadil stops itself
// at --time-limit; this is the backstop for a wedged browser, so a run cannot hold a job open.
const GRACE_SECONDS = 120;
// `bombadil trace --json` prints one object per state, snapshots included, so the answer is read
// with room to spare rather than the 1 MB a child process gets by default.
const MAX_BUFFER = 64 * 1024 * 1024;

/**
 * What one run explored, read from the trace it wrote.
 * @typedef {object} Explored
 * @property {number} states how many states the run reached
 * @property {[string, number][]} actions each kind of action and how many times it was taken
 * @property {string[]} locations every URL the run reached
 */

/**
 * One property the run broke, and the page it broke on.
 * @typedef {object} Broken
 * @property {string} property the property's name, as bombadil prints it
 * @property {string} url the page it was broken on
 */

/**
 * What the check found. `skip` is a repository with no site to drive, and it says so rather than
 * passing quietly.
 * @typedef {object} Result
 * @property {"pass"|"violation"|"skip"|"error"} status
 * @property {string} [reason] why it was skipped, or what stopped it running
 * @property {number} [states]
 * @property {[string, number][]} [actions]
 * @property {string[]} [locations]
 * @property {{total: number, reached: string[], missed: string[]}} [pages] every page the site
 *   has, which of them the run reached, and which it did not
 * @property {number} [seconds]
 * @property {Broken[]} [violations]
 * @property {string} [output] what bombadil itself said
 * @property {string} [trace] the trace file the run kept
 * @property {string} [url] the origin the run drove
 */

/**
 * Serve the site on a port the operating system picks, the way the accessibility check does.
 * @returns {Promise<{url: string, close: () => Promise<void>}>}
 */
function serve() {
  const static_ = server();
  return new Promise((resolve, reject) => {
    static_.on("error", reject);
    static_.listen(0, "127.0.0.1", () => {
      const address = /** @type {import("net").AddressInfo} */ (
        static_.address()
      );
      resolve({
        url: "http://127.0.0.1:" + address.port + "/",
        close: () =>
          new Promise((done) => {
            static_.closeAllConnections();
            static_.close(() => done(undefined));
          }),
      });
    });
  });
}

/**
 * The environment bombadil is given: this machine's Chrome, under the name bombadil reads. The
 * accessibility check looks for `CHROME_PATH`, so a box that sets that one works here too.
 * @param {Record<string, string|undefined>} env
 * @returns {Record<string, string|undefined>}
 */
function chromeEnv(env) {
  if (!env.CHROME && env.CHROME_PATH)
    return Object.assign({}, env, { CHROME: env.CHROME_PATH });
  return env;
}

/**
 * One bombadil run, with a hard stop after the time limit plus the grace. Asynchronous on
 * purpose: the site is served from this process, and a run that blocked the event loop would
 * leave the browser waiting for a page nothing was answering for.
 * @param {{url: string, seconds: number, grace?: number}} o
 * @returns {Promise<{code: number|null, output: string, timedOut: boolean}>}
 */
function run(o) {
  const grace = o.grace === undefined ? GRACE_SECONDS : o.grace;
  fs.mkdirSync(path.dirname(TRACE), { recursive: true });
  const args = [
    "browser",
    "test",
    "--headless",
    "--no-sandbox",
    "--exit-on-violation",
    "--time-limit",
    o.seconds + "s",
    "--output-path",
    TRACE,
    "--output-path-overwrite",
    o.url,
  ];
  return new Promise((resolve) => {
    const child = spawn(BIN, args, { cwd: ROOT, env: chromeEnv(process.env) });
    /** @type {string[]} */
    const out = [];
    let timedOut = false;
    const timer = setTimeout(
      () => {
        timedOut = true;
        child.kill("SIGKILL");
      },
      (o.seconds + grace) * 1000,
    );
    child.stdout.on("data", (/** @type {Buffer} */ d) => out.push(String(d)));
    child.stderr.on("data", (/** @type {Buffer} */ d) => out.push(String(d)));
    child.on("error", (/** @type {Error} */ e) => {
      clearTimeout(timer);
      resolve({ code: null, output: out.join("") + e.message, timedOut });
    });
    child.on("close", (/** @type {number|null} */ code) => {
      clearTimeout(timer);
      resolve({ code, output: out.join(""), timedOut });
    });
  });
}

/**
 * The trace bombadil wrote, as one JSON object per state. An unreadable or missing trace is an
 * empty string: the run is then reported as having explored nothing, which fails the check.
 * @returns {string}
 */
function readTrace() {
  const r = spawnSync(BIN, ["trace", "--json", TRACE], {
    cwd: ROOT,
    encoding: "utf8",
    maxBuffer: MAX_BUFFER,
  });
  return r.status === 0 ? r.stdout || "" : "";
}

/**
 * What one run explored, read from the trace it wrote.
 * @param {string} json one JSON object per line, as `bombadil trace --json` prints it
 * @returns {Explored}
 */
function explored(json) {
  /** @type {Map<string, number>} */
  const actions = new Map();
  /** @type {Set<string>} */
  const locations = new Set();
  let states = 0;
  for (const line of json.split("\n")) {
    if (!line.trim()) continue;
    const state = JSON.parse(line);
    states++;
    // An action with parameters arrives as {Name: parameters}; one without arrives as its own
    // name. Both count as the same kind of action.
    const action = state.metadata && state.metadata.action;
    const names =
      typeof action === "string" ? [action] : action ? Object.keys(action) : [];
    for (const name of names) actions.set(name, (actions.get(name) || 0) + 1);
    const url =
      state.metadata && state.metadata.state && state.metadata.state.url;
    if (url) locations.add(url);
  }
  const counted = [...actions.entries()].sort(
    (a, b) => b[1] - a[1] || a[0].localeCompare(b[0]),
  );
  return { states, actions: counted, locations: [...locations].sort() };
}

/**
 * Which of the site's pages the run reached. The page list is fixed, and it is the one the
 * accessibility check walks, so a run that covered a corner of the site says so instead of passing
 * as though it had seen all of it. A pass that cannot tell "all good" from "never got there" is
 * not a pass (Irvan, 28 Dec 2026).
 * @param {string[]} locations every URL the run reached
 * @returns {{total: number, reached: string[], missed: string[]}}
 */
function coverage(locations) {
  const seen = new Set(
    locations.map((one) => {
      try {
        return new URL(one).pathname;
      } catch {
        return one;
      }
    }),
  );
  const all = pages().map((page) => page.url);
  return {
    total: all.length,
    reached: all.filter((url) => seen.has(url)),
    missed: all.filter((url) => !seen.has(url)),
  };
}

/**
 * The pages line: how much of the site this run actually drove, and which pages it never opened.
 * @param {{total: number, reached: string[], missed: string[]}|undefined} walked
 * @returns {string} one line, or nothing when there is no page list to compare against
 */
function walkedLine(walked) {
  if (!walked || !walked.total) return "";
  if (!walked.missed.length)
    return "bombadil: every one of the " + walked.total + " pages was reached";
  return (
    "bombadil: reached " +
    walked.reached.length +
    " of " +
    walked.total +
    " pages in the time it had; not reached: " +
    walked.missed.join(", ")
  );
}

/**
 * The property violations a trace records, in the order the run found them.
 * @param {string} json
 * @returns {Broken[]}
 */
function violations(json) {
  /** @type {Broken[]} */
  const out = [];
  for (const line of json.split("\n")) {
    if (!line.trim()) continue;
    const state = JSON.parse(line);
    const broken = (state.metadata && state.metadata.violations) || [];
    for (const one of broken)
      out.push({
        property: one.name,
        url: (state.metadata.state && state.metadata.state.url) || "",
      });
  }
  return out;
}

/**
 * The number after a flag, or the fallback when the flag is missing or not a number.
 * @param {string[]} argv
 * @param {string} name
 * @param {number} fallback
 * @returns {number}
 */
function flag(argv, name, fallback) {
  const at = argv.indexOf(name);
  const value = at > -1 ? Number(argv[at + 1]) : NaN;
  return Number.isFinite(value) && value > 0 ? value : fallback;
}

/**
 * Run the check against the site in this repository.
 * @param {number} seconds how long to explore for
 * @returns {Promise<Result>}
 */
async function main(seconds) {
  if (!fs.existsSync(path.join(ROOT, "site")))
    return {
      status: "skip",
      reason:
        "this repository has no site/ directory, so it builds no site and there is no page to drive",
    };
  const served = await serve();
  let ran;
  try {
    ran = await run({ url: served.url, seconds });
  } finally {
    await served.close();
  }
  const json = readTrace();
  const found = json ? violations(json) : [];
  if (ran.code === 2 || found.length)
    return {
      status: "violation",
      violations: found.length
        ? found
        : [{ property: "a property bombadil checks", url: served.url }],
      states: json ? explored(json).states : 0,
      seconds,
      output: ran.output,
      trace: TRACE,
      url: served.url,
    };
  if (ran.code !== 0)
    return {
      status: "error",
      reason: ran.timedOut
        ? "the run did not finish within " + (seconds + GRACE_SECONDS) + "s"
        : "bombadil exited " + ran.code,
      output: ran.output,
    };
  const seen = explored(json);
  if (!seen.states || !seen.actions.length)
    return {
      status: "error",
      reason:
        "the run reached " +
        seen.states +
        " states with " +
        seen.actions.length +
        " kinds of action, so a pass here would say nothing about the site",
      output: ran.output,
    };
  return {
    status: "pass",
    states: seen.states,
    actions: seen.actions,
    locations: seen.locations,
    pages: coverage(seen.locations),
    seconds,
  };
}

/**
 * What one run explored, in one line: the count, the pages and the kinds of action are what makes
 * a green run different from a run that drove nothing.
 * @param {Explored} seen
 * @param {number} seconds
 * @returns {string}
 */
function summary(seen, seconds) {
  const kinds = seen.actions
    .map(([name, count]) => count + " " + name)
    .join(", ");
  return (
    seen.states +
    " states over " +
    seen.locations.length +
    (seen.locations.length === 1 ? " page" : " pages") +
    " in " +
    seconds +
    "s: " +
    kinds
  );
}

/**
 * Print what the check found, in the shape the other checks print, and set the exit code.
 * @param {Result} r
 * @returns {number}
 */
function report(r) {
  if (r.status === "skip") {
    console.log("bombadil: skipped: " + r.reason);
    return 0;
  }
  if (r.status === "error") {
    console.log("bombadil: " + r.reason);
    if (r.output) console.log(r.output.trimEnd());
    return 1;
  }
  if (r.status === "pass") {
    console.log(
      "bombadil: " +
        summary(
          {
            states: r.states || 0,
            actions: r.actions || [],
            locations: r.locations || [],
          },
          r.seconds || 0,
        ),
    );
    console.log(walkedLine(r.pages));
    return 0;
  }
  const broken = r.violations || [];
  const origin = r.url || "http://127.0.0.1/";
  for (const one of broken)
    console.log("bombadil: " + (one.url || origin) + ": " + one.property);
  console.log(
    "bombadil: replay it: .tools/bin/bombadil browser test '" +
      origin +
      "' --headless --no-sandbox --reproduce .tools/bombadil/trace.bin",
  );
  console.log(
    "bombadil: serve the site on that port first: node tools/bombadil_check.js --serve --port " +
      new URL(origin).port,
  );
  if (r.output) {
    console.log("--- bombadil said ---");
    console.log(r.output.trimEnd());
  }
  const states = r.states || 0;
  console.log(
    "bombadil: " +
      broken.length +
      (broken.length === 1 ? " violation" : " violations") +
      " in " +
      states +
      (states === 1 ? " state" : " states"),
  );
  return 1;
}

/**
 * The command line: `--seconds N` sets the time limit, `--serve --port N` only serves the site,
 * which is how a kept trace is replayed.
 * @param {string[]} argv
 * @returns {Promise<number>}
 */
async function entry(argv) {
  if (argv.includes("--serve")) {
    const static_ = server();
    const port = flag(argv, "--port", 0);
    await new Promise((done) => static_.listen(port, "127.0.0.1", done));
    const address = /** @type {import("net").AddressInfo} */ (
      static_.address()
    );
    console.log(
      "serving site/ at http://127.0.0.1:" +
        address.port +
        "/ - replay a trace against it, then stop this with ctrl-c",
    );
    return 0;
  }
  return report(await main(flag(argv, "--seconds", DEFAULT_SECONDS)));
}

if (require.main === module)
  entry(process.argv.slice(2)).then((code) => {
    process.exitCode = code;
  });

module.exports = {
  DEFAULT_SECONDS,
  TRACE,
  chromeEnv,
  coverage,
  entry,
  explored,
  flag,
  main,
  readTrace,
  report,
  run,
  serve,
  summary,
  violations,
  walkedLine,
};
