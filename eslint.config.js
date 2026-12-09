// Lint for the site's scripts. CI only; see .github/workflows/code-checks.yml.
// Nothing here changes the pages.
const js = require("@eslint/js"),
  globals = require("globals");
module.exports = [
  {
    files: ["site/**/*.js", "examples/**/*.js"],
    // vendored third-party library (Tangle, mootools), not our code
    ignores: ["examples/indomie/tangle/lib/**"],
    languageOptions: {
      sourceType: "script",
      ecmaVersion: 2022,
      globals: { ...globals.browser },
    },
    rules: {
      ...js.configs.recommended.rules,
      "no-redeclare": ["error", { builtinGlobals: false }],
      // localStorage can fail; ignoring is the intent
      "no-empty": ["error", { allowEmptyCatch: true }],
      "no-unused-vars": [
        "error",
        { vars: "local", args: "none", caughtErrors: "none" },
      ],
    },
  },
  {
    // node scripts that live next to the pages they build
    files: ["site/bendang/rules-graph/**"],
    languageOptions: {
      sourceType: "commonjs",
      globals: { ...globals.node },
    },
  },
  {
    // widgets extending the vendored Tangle library
    files: ["examples/**"],
    languageOptions: {
      globals: { Tangle: "readonly" },
    },
  },
];
