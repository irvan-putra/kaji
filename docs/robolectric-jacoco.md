# Robolectric and JaCoCo: a green suite that measures nothing

Page: <https://vanipy.com/kaji/robolectric-jacoco/>

Found while putting coverage over jumpa's JVM tests, 22 Dec 2026. Nothing was measured on a device; every number here is from a local Gradle run on that day, with Robolectric 4.14.1, JaCoCo 0.8.12 and Gradle 8.10.2.

## What happened

jumpa's JVM tests were green and the report said 9.2% of instructions. Sixteen tests were running. The two classes they exercised were reported at zero instructions, zero lines and zero methods.

The suite was not under-tested. It was not being measured.

## Why

JaCoCo instruments a class as it loads and records each hit against a line in a source file, so it asks the classloader for the class's code location. A class loaded by the application classloader has one. Robolectric defines the app's classes in its own sandbox classloader, which reads the same class file from the same directory and reports no code location. JaCoCo skips a class without one: the code runs, nothing is recorded.

The fix is the agent setting `includeNoLocationClasses` (`setIncludeNoLocationClasses(true)` on the Gradle `JacocoTaskExtension`), with `jdk.internal.*` excluded because the JDK's loader is not the app's code.

## The number, before and after

Same code, same tests, one Gradle line apart. The first row is a run of 61 tests; the second is the run that added the line and no test.

| Run                                       | Instructions      | Branches        | Lines           | Functions     |
| ----------------------------------------- | ----------------- | --------------- | --------------- | ------------- |
| Robolectric tests, agent as it comes      | 9.2% (323/3498)   | 22.7% (59/260)  | 7.1% (51/722)   | 15.1% (13/86) |
| Same tests, `includeNoLocationClasses` on | 41.1% (1439/3498) | 43.5% (113/260) | 39.6% (286/722) | 41.9% (36/86) |

The first number was not zero because two of jumpa's classes have plain JUnit tests that never go through Robolectric. Those were measured correctly, which is exactly what makes the wrong number look plausible.

## How to recognise it

- The tests are green, and the classes they are about sit at exactly zero on all four measures.
- Adding a test does not move the number, not even by one instruction.
- The classes that do show coverage are the ones tested with plain JUnit, with no Robolectric runner.

The question is not "why is coverage low" but "is the instrumented class the one the test loaded".

## What this does not cover

- Instrumented tests on a device or emulator are a separate measurement with a separate agent and report.
- The percentages are one project's. The setting is the part that carries over.

## Sources

- JaCoCo agent options, including `inclnolocationclasses`: <https://www.jacoco.org/jacoco/trunk/doc/agent.html>
- Gradle's `JacocoTaskExtension`: <https://docs.gradle.org/current/dsl/org.gradle.testing.jacoco.plugins.JacocoTaskExtension.html>
- The run that showed it, and the fix: <https://github.com/irvan-putra/jumpa/pull/4>
