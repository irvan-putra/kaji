# Camera lag in three.js: smoothing, stutter and input delay, and how to fix each

Markdown copy of https://vanipy.com/kaji/threejs-camera-lag/ . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Reference · 5 Dec 2026

"Camera lag" in a three.js scene is usually one of three different problems: the smooth-follow trail you actually want but tuned wrong, stutter from work the browser cannot finish in a frame, or a delay between input and the camera's response. Each has a different fix, and fixing the wrong one wastes an evening. This note separates the three and gives the standard fix for each, with the smallest working pattern.

**Proven vs not.** This is a reference note, not a project log. The API facts come from the official three.js documentation, checked 5 Dec 2026 (see Sources). The code snippets are minimal patterns written for this page; they were not run against a specific app. The tuning values (lambda, pixel ratio cap) are starting points, not measured optima.

## First: which lag do you mean?

| What you see | What it is | Where to fix it |
| --- | --- | --- |
| The camera trails behind the thing it follows, or snaps to it instantly and you want a trail | Smooth-follow smoothing: a feature, just tuned wrong or done with a frame-rate-dependent lerp | Smooth follow section below |
| Camera motion is choppy or hitches every second or so, even in a scene that looks light | Stutter: frame drops, usually garbage-collection pauses or too much per-frame work | Stutter section below |
| The camera reacts a beat after you drag, scroll or press a key | Input delay: input handled in the wrong place, or damping never actually applied | Input delay section below |

If you are not sure which one you have, jump to Measure first; five minutes of measuring beats an hour of guessing.

## Smooth follow: damp, do not lerp

The classic follow-cam bug is `camera.position.lerp(target, 0.1)` in the render loop. It looks fine on your machine, then feels twice as snappy on a 120 Hz screen and sluggish on a slow one, because the 0.1 factor is applied once per frame, not per second. The feel of the camera becomes a side effect of the frame rate.

The fix is exponential damping with a time delta. three.js has it built in: `THREE.MathUtils.damp(current, goal, lambda, dt)`. The `lambda` parameter is the tightness in inverse seconds: higher is snappier, lower gives a longer trail. Because it takes the frame time, the same code feels identical at 30, 60 and 144 fps.

```js
const clock = new THREE.Clock();
const desired = new THREE.Vector3();   // reused every frame, see Stutter
const offset = new THREE.Vector3(0, 3, 6); // camera sits behind and above

function animate() {
  requestAnimationFrame(animate);
  const dt = Math.min(clock.getDelta(), 0.1); // clamp: no jump after a hidden tab

  desired.copy(target.position).add(offset);
  camera.position.x = THREE.MathUtils.damp(camera.position.x, desired.x, 4, dt);
  camera.position.y = THREE.MathUtils.damp(camera.position.y, desired.y, 4, dt);
  camera.position.z = THREE.MathUtils.damp(camera.position.z, desired.z, 4, dt);
  camera.lookAt(target.position);

  renderer.render(scene, camera);
}
```

- **Get dt from `Clock.getDelta()`**, not from a hardcoded 1/60. Clamp it (`Math.min(dt, 0.1)`) so a background tab or a breakpoint does not teleport the camera on the next frame.
- **Update the camera inside the render loop**, driven by `requestAnimationFrame`. Updating it from `setInterval` or from event handlers decouples camera changes from actual frames: you either move the camera for frames that never get drawn, or draw frames with a stale camera.
- **Tune lambda, not the frame rate.** Around 4 to 6 feels like a normal action-game follow; 1 to 2 is a lazy cinematic trail. There is no correct value, so expose it and try.
- **When you want zero lag** (first-person aiming, cursor-following), do not damp at all: copy the position directly. Damping is only for when a trail is the look you want.

## Stutter: where the hitches come from

Stutter is the browser failing to finish a frame in time. The usual suspects, in the order worth checking:

- **Allocations inside the loop.** Every `new THREE.Vector3()` (or object, array, closure) created per frame is garbage the collector must later collect, and a collection pause is a visible hitch. The pattern: create temp objects once outside the loop and reuse them, the way `desired` is reused in the snippet above. This is the most common cause of the "hitch every second or so" rhythm.
- **Per-frame scene work that does not need to be per-frame.** Static objects keep their matrices recomputed unless you set `object.matrixAutoUpdate = false` (and call `updateMatrix()` when you do move one). Frustum culling is already on by default per object (`object3D.frustumCulled`), so check you have not disabled it.
- **Too many pixels.** `renderer.setPixelRatio(window.devicePixelRatio)` on a high-density phone can multiply fragment work by 4 or more. Cap it: `renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))`. This is often the single biggest win on mobile.
- **Too many draw calls.** `renderer.info.render.calls` tells you the count each frame; thousands of calls means merging geometry or instancing matters more than anything in this note.
- **Long tasks sharing the frame.** Parsing a file, building geometry or running heavy logic between frames blocks the render; the camera cannot move while the main thread is busy. Move the work to a worker, or split it across frames.

## Input delay: from pointer to pixels

- **OrbitControls damping needs a per-frame update.** With `controls.enableDamping = true`, the controls glide after you release, but only if `controls.update()` is called every frame. Forgotten, the controls still respond, just without the smoothing, which reads as harsh start-stop motion. Called twice per frame, damping runs at double speed.
- **Do not move the camera in the event handler.** Pointer and wheel events fire at their own rate, often faster than frames render. Handling them by mutating the camera directly wastes work on updates nobody sees and can jitter. Store the latest event (or a delta) and apply it once, in the render loop.
- **Fixed-timestep targets.** If the thing the camera follows moves in fixed physics steps while frames render faster, chasing the raw position stutters at the step rate. Interpolate the followed position between the previous and current step before the camera damps toward it.
- **Listeners that block the browser.** Non-passive `wheel` and `touchmove` listeners force the browser to wait on your handler before scrolling or zooming, which adds latency on touch devices. If you do not call `preventDefault()`, register them with `{ passive: true }`.

## Measure before tuning

- **Frame rate and frame time:** the stats.js panel (mrdoob's, linked in Sources) shows FPS and milliseconds per frame; the ms panel is the one that tells you whether you have headroom.
- **Scene cost:** `renderer.info.render.calls` and `renderer.info.render.triangles`, printed once or watched live.
- **Real hitches:** a Chrome DevTools Performance recording shows dropped frames, long tasks and garbage-collection pauses on a timeline, which separates "slow every frame" from "a hitch every second".
- **One change at a time.** Each fix above is cheap to try, but apply them one at a time and re-measure, or you will not know which one worked.

## Quick checklist

- Camera updated only in the `requestAnimationFrame` loop
- `MathUtils.damp` with `Clock.getDelta()`, clamped, instead of fixed-factor `lerp`
- No `new` in the loop; temp vectors created once and reused
- `controls.update()` exactly once per frame when damping is on
- Pixel ratio capped, `matrixAutoUpdate = false` on static objects
- Input events stored, applied in the loop; passive listeners where no `preventDefault`
- stats.js and `renderer.info` checked before and after each change

## Sources

All checked 5 Dec 2026.

- **three.js docs, MathUtils** (damp, lerp): [threejs.org/docs/pages/MathUtils.html](https://threejs.org/docs/pages/MathUtils.html)
- **three.js docs, Clock** (getDelta): [threejs.org/docs/pages/Clock.html](https://threejs.org/docs/pages/Clock.html)
- **three.js docs, OrbitControls** (enableDamping and the per-frame update requirement): [threejs.org/docs/pages/OrbitControls.html](https://threejs.org/docs/pages/OrbitControls.html)
- **three.js docs, Object3D** (frustumCulled, matrixAutoUpdate): [threejs.org/docs/pages/Object3D.html](https://threejs.org/docs/pages/Object3D.html)
- **three.js docs, WebGLRenderer** (setPixelRatio, info): [threejs.org/docs/pages/WebGLRenderer.html](https://threejs.org/docs/pages/WebGLRenderer.html)
- **stats.js:** [github.com/mrdoob/stats.js](https://github.com/mrdoob/stats.js/)
