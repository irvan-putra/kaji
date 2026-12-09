# Camera lag in three.js: smoothing, stutter and input delay, and how to fix each

Markdown copy of https://vanipy.com/kaji/threejs-camera-lag/ . Built with AI assistance (Instinct
and others). Not everything has been reviewed by Irvan.

Kaji / Reference · 5 Dec 2026

"Camera lag" in a three.js scene is usually one of three different problems: the smooth-follow trail
you actually want but tuned wrong, stutter from work the browser cannot finish in a frame, or a
delay between input and the camera's response. Each has a different fix, and fixing the wrong one
wastes an evening. This note separates the three and gives the standard fix for each, with the
smallest working pattern.

**Proven vs not.** This is a reference note, not a project log. The API facts come from the official
three.js documentation, checked 5 Dec 2026 (see Sources). The code snippets are minimal patterns
written for this page; they were not run against a specific app. The tuning values (lambda, pixel
ratio cap) are starting points, not measured optima.

## First: which lag do you mean?

| What you see                                                                                 | What it is                                                                                    | Where to fix it             |
| -------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | --------------------------- |
| The camera trails behind the thing it follows, or snaps to it instantly and you want a trail | Smooth-follow smoothing: a feature, just tuned wrong or done with a frame-rate-dependent lerp | Smooth follow section below |
| Camera motion is choppy or hitches every second or so, even in a scene that looks light      | Stutter: frame drops, usually garbage-collection pauses or too much per-frame work            | Stutter section below       |
| The camera reacts a beat after you drag, scroll or press a key                               | Input delay: input handled in the wrong place, or damping never actually applied              | Input delay section below   |

Two sections cover specific cases: a scripted flythrough camera, using the fantasi repo as the
example, and a third-person follow camera for a game. If you are not sure which lag you have, jump
to Measure first; five minutes of measuring beats an hour of guessing.

## Smooth follow: damp, do not lerp

The classic follow-cam bug is `camera.position.lerp(target, 0.1)` in the render loop. It looks fine
on your machine, then feels twice as snappy on a 120 Hz screen and sluggish on a slow one, because
the 0.1 factor is applied once per frame, not per second. The feel of the camera becomes a side
effect of the frame rate.

The fix is exponential damping with a time delta. three.js has it built in:
`THREE.MathUtils.damp(current, goal, lambda, dt)`. The `lambda` parameter is the tightness in
inverse seconds: higher is snappier, lower gives a longer trail. Because it takes the frame time,
the same code feels identical at 30, 60 and 144 fps.

```js
const clock = new THREE.Clock();
const desired = new THREE.Vector3(); // reused every frame, see Stutter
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

- **Get dt from `Clock.getDelta()`**, not from a hardcoded 1/60. Clamp it (`Math.min(dt, 0.1)`) so a
  background tab or a breakpoint does not teleport the camera on the next frame.
- **Update the camera inside the render loop**, driven by `requestAnimationFrame`. Updating it from
  `setInterval` or from event handlers decouples camera changes from actual frames: you either move
  the camera for frames that never get drawn, or draw frames with a stale camera.
- **Tune lambda, not the frame rate.** Around 4 to 6 feels like a normal action-game follow; 1 to 2
  is a lazy cinematic trail. There is no correct value, so expose it and try.
- **When you want zero lag** (first-person aiming, cursor-following), do not damp at all: copy the
  position directly. Damping is only for when a trail is the look you want.

## Stutter: where the hitches come from

Stutter is the browser failing to finish a frame in time. The usual suspects, in the order worth
checking:

- **Allocations inside the loop.** Every `new THREE.Vector3()` (or object, array, closure) created
  per frame is garbage the collector must later collect, and a collection pause is a visible hitch.
  The pattern: create temp objects once outside the loop and reuse them, the way `desired` is reused
  in the snippet above. This is the most common cause of the "hitch every second or so" rhythm.
- **Per-frame scene work that does not need to be per-frame.** Static objects keep their matrices
  recomputed unless you set `object.matrixAutoUpdate = false` (and call `updateMatrix()` when you do
  move one). Frustum culling is already on by default per object (`object3D.frustumCulled`), so
  check you have not disabled it.
- **Too many pixels.** `renderer.setPixelRatio(window.devicePixelRatio)` on a high-density phone can
  multiply fragment work by 4 or more. Cap it:
  `renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))`. This is often the single biggest
  win on mobile.
- **Too many draw calls.** `renderer.info.render.calls` tells you the count each frame; thousands of
  calls means merging geometry or instancing matters more than anything in this note.
- **Long tasks sharing the frame.** Parsing a file, building geometry or running heavy logic between
  frames blocks the render; the camera cannot move while the main thread is busy. Move the work to a
  worker, or split it across frames.

## Input delay: from pointer to pixels

- **OrbitControls damping needs a per-frame update.** With `controls.enableDamping = true`, the
  controls glide after you release, but only if `controls.update()` is called every frame.
  Forgotten, the controls still respond, just without the smoothing, which reads as harsh start-stop
  motion. Called twice per frame, damping runs at double speed.
- **Do not move the camera in the event handler.** Pointer and wheel events fire at their own rate,
  often faster than frames render. Handling them by mutating the camera directly wastes work on
  updates nobody sees and can jitter. Store the latest event (or a delta) and apply it once, in the
  render loop.
- **Fixed-timestep targets.** If the thing the camera follows moves in fixed physics steps while
  frames render faster, chasing the raw position stutters at the step rate. Interpolate the followed
  position between the previous and current step before the camera damps toward it.
- **Listeners that block the browser.** Non-passive `wheel` and `touchmove` listeners force the
  browser to wait on your handler before scrolling or zooming, which adds latency on touch devices.
  If you do not call `preventDefault()`, register them with `{ passive: true }`.

## Cinematic flythrough cameras: keyframes, not follow

A flythrough has no player to follow. The camera runs on a script: keyframes (position plus look-at
target) with a hold and a fly time per beat. The lag problems differ from a game camera. There is no
input delay, and the "trail" is the whole look. What goes wrong is uneven motion and frame-rate
dependence.

A worked example is Irvan's [fantasi](https://github.com/irvan-putra/fantasi) repo, an auto-playing
three.js film over a fantasy version of Green Pramuka. Its camera code (`site/v2/app.js`, read 5
Dec 2026) does three things worth copying:

- **Progress comes from the clock, not from the frame count.** It reads `THREE.Clock` elapsed time
  and works out where the camera is from that, wrapped with a modulo so the film loops. A phone that
  drops frames shows fewer frames of the same path, not a slower film.
- **Each fly segment is eased with smoothstep** between two keys, and position and look-at target
  are blended with the same factor.
- **Pixel ratio is capped** (1.75 in that file) and the scene is kept to about 39 draw calls,
  because the target is a mid-range phone.

```js
// Pattern from the fantasi flythrough: per-segment smoothstep between keys
const smooth = (t) => t * t * (3 - 2 * t);
const f = smooth(Math.min(1, (t - seg.start) / seg.dur));
camera.position.set(
  a.pos[0] + (b.pos[0] - a.pos[0]) * f,
  a.pos[1] + (b.pos[1] - a.pos[1]) * f,
  a.pos[2] + (b.pos[2] - a.pos[2]) * f,
);
camera.lookAt(/* same blend of a.look and b.look */);
```

Two limits of that pattern, if you build on it:

- **Smoothstep per segment makes the camera slow to a stop at every key.** That suits a
  hold-then-fly film with title cards, which is what fantasi does. If you want one continuous move,
  the speed dip at each key reads as stutter even at a perfect frame rate. Use one
  `CatmullRomCurve3` through all the keys (default type `centripetal`) and sample it with
  `getPointAt`, which spaces samples by length, unlike `getPoint`.
- **Authored keys are not collision-checked.** The code has no runtime test against buildings.
  Staying out of walls depends on where the keys were placed, and a curve can bulge between two keys
  and clip a corner that a straight line would miss. After switching to a curve, scrub the whole
  path once and look at the corners.

```js
// One continuous path: no stop at every key, constant speed
const path = new THREE.CatmullRomCurve3(
  keys.map((k) => new THREE.Vector3(...k.pos)),
);
const look = new THREE.CatmullRomCurve3(
  keys.map((k) => new THREE.Vector3(...k.look)),
);
const p = new THREE.Vector3(),
  l = new THREE.Vector3(); // reused, see Stutter

function frame(ms) {
  const u = (ms / TOTAL_MS) % 1; // time decides progress, not frame count
  path.getPointAt(u, p); // getPointAt: equal distance per step
  look.getPointAt(u, l);
  camera.position.copy(p);
  camera.lookAt(l);
}
```

Also check the loop seam. In fantasi the last key holds and the first beat starts again, so the loop
restarts with a cut. That is fine for a film; for a seamless loop, make the curve `closed`.

## Game cameras: third-person follow with collision, zoom and lock-on

This part is a generic pattern for a playable game with a player character, for example a fantasy
action game. It is not tied to any particular project. Four things make a follow camera feel right,
and each ties back to the lag causes above.

- **Aim at a pivot, not at the feet.** Point the camera at a spot around the shoulders. Aiming at
  the origin of a character model makes the screen rise and fall with every step.
- **Collision with a raycast.** Cast a ray from the pivot toward where the camera wants to be. If it
  hits something closer than that, put the camera in front of the hit. Without this, the camera ends
  up inside walls and trees.
- **Pull in fast, ease out slowly.** When the wall is close, the camera must move at once or the
  lens clips through. When the way is clear, drift back out. The two directions want different
  damping lambdas.
- **Damp the follow, not the aim.** Damp the position as in Smooth follow. Keep the look-at close to
  the pivot, so the player stays where the eye expects.

```js
const raycaster = new THREE.Raycaster();
const pivot = new THREE.Vector3();
const wanted = new THREE.Vector3();
const desiredPos = new THREE.Vector3();
const dir = new THREE.Vector3();
const idealOffset = new THREE.Vector3(0, 2.2, 5); // behind and above the player
let dist = idealOffset.length(); // current boom length

function followCamera(dt) {
  pivot.copy(player.position).y += 1.6; // aim at the shoulders, not the feet
  wanted.copy(idealOffset).applyQuaternion(player.quaternion).add(pivot);

  // 1. collision: cast from the player toward the ideal camera spot
  dir.subVectors(wanted, pivot);
  const ideal = dir.length();
  dir.normalize();
  raycaster.set(pivot, dir);
  raycaster.far = ideal;
  const hit = raycaster.intersectObjects(colliders, false)[0];
  const goal = hit ? Math.max(hit.distance - 0.3, 0.8) : ideal;

  // 2. pull in fast, ease out slowly, so walls never clip the lens
  const lambda = goal < dist ? 20 : 3;
  dist = THREE.MathUtils.damp(dist, goal, lambda, dt);

  // 3. place the camera on that ray, then damp the sideways follow
  desiredPos.copy(pivot).addScaledVector(dir, dist);
  camera.position.x = THREE.MathUtils.damp(
    camera.position.x,
    desiredPos.x,
    6,
    dt,
  );
  camera.position.y = THREE.MathUtils.damp(
    camera.position.y,
    desiredPos.y,
    6,
    dt,
  );
  camera.position.z = THREE.MathUtils.damp(
    camera.position.z,
    desiredPos.z,
    6,
    dt,
  );
  camera.lookAt(pivot);
}
```

`Raycaster.far` limits hits to objects closer than that distance, so the ray stops at the ideal
camera spot. Pass a short list of collider meshes (walls, big props), not the whole scene:
raycasting against every mesh each frame is its own source of stutter. For dense geometry, use
simplified invisible collision meshes.

### Zoom

Keep the zoom as a single number, the boom length, and clamp it (for example 2 to 10). The wheel or
pinch changes the goal value; the damp in the code above then smooths the change. Because the
collision result also feeds that distance, zoom and wall avoidance never fight each other. Read
wheel and pinch events into a stored delta and apply it once per frame, as in Input delay.

### Lock-on

For locking onto an enemy, move the look target, not the camera. A halfway point between player and
target keeps both in view; damp it so switching targets pans instead of snapping.

```js
// Lock-on: blend the look target toward the enemy, keep the player in frame
lookGoal.lerpVectors(pivot, enemy.position, 0.5); // halfway: both stay visible
look.x = THREE.MathUtils.damp(look.x, lookGoal.x, 8, dt);
look.y = THREE.MathUtils.damp(look.y, lookGoal.y, 8, dt);
look.z = THREE.MathUtils.damp(look.z, lookGoal.z, 8, dt);
camera.lookAt(look);
```

- **Update order matters.** Move the player first, then the camera, in the same frame. A camera that
  runs before the player moves chases last frame's position, which reads as lag even at a high frame
  rate.
- **Interpolate fixed-step physics** before the camera chases it, as in Input delay.
- **Mouse look and touch:** store the yaw and pitch delta from input and apply it in the loop. Clamp
  pitch so the camera cannot flip over the player. Do not damp this input if you want it to feel
  immediate; damp only the position.
- **Not tested:** none of this was run against a game. The lambdas (20 out, 3 in, 6 follow, 8
  lock-on) and the 0.3 wall margin are starting points to tune.

## Measure before tuning

- **Frame rate and frame time:** the stats.js panel (mrdoob's, linked in Sources) shows FPS and
  milliseconds per frame; the ms panel is the one that tells you whether you have headroom.
- **Scene cost:** `renderer.info.render.calls` and `renderer.info.render.triangles`, printed once or
  watched live.
- **Real hitches:** a Chrome DevTools Performance recording shows dropped frames, long tasks and
  garbage-collection pauses on a timeline, which separates "slow every frame" from "a hitch every
  second".
- **One change at a time.** Each fix above is cheap to try, but apply them one at a time and
  re-measure, or you will not know which one worked.

## Quick checklist

- Camera updated only in the `requestAnimationFrame` loop
- `MathUtils.damp` with `Clock.getDelta()`, clamped, instead of fixed-factor `lerp`
- No `new` in the loop; temp vectors created once and reused
- `controls.update()` exactly once per frame when damping is on
- Pixel ratio capped, `matrixAutoUpdate = false` on static objects
- Input events stored, applied in the loop; passive listeners where no `preventDefault`
- Flythrough: time-driven progress; one curve with `getPointAt` if you do not want a stop at each
  key
- Follow camera: raycast to a short collider list, pull in fast, ease out slowly, camera updated
  after the player
- stats.js and `renderer.info` checked before and after each change

## Sources

All checked 5 Dec 2026.

- **three.js docs, MathUtils** (damp, lerp):
  [threejs.org/docs/pages/MathUtils.html](https://threejs.org/docs/pages/MathUtils.html)
- **three.js docs, Clock** (getDelta):
  [threejs.org/docs/pages/Clock.html](https://threejs.org/docs/pages/Clock.html)
- **three.js docs, OrbitControls** (enableDamping and the per-frame update requirement):
  [threejs.org/docs/pages/OrbitControls.html](https://threejs.org/docs/pages/OrbitControls.html)
- **three.js docs, Object3D** (frustumCulled, matrixAutoUpdate):
  [threejs.org/docs/pages/Object3D.html](https://threejs.org/docs/pages/Object3D.html)
- **three.js docs, WebGLRenderer** (setPixelRatio, info):
  [threejs.org/docs/pages/WebGLRenderer.html](https://threejs.org/docs/pages/WebGLRenderer.html)
- **three.js docs, Raycaster** (far, set, intersectObjects):
  [threejs.org/docs/pages/Raycaster.html](https://threejs.org/docs/pages/Raycaster.html)
- **three.js docs, CatmullRomCurve3** (centripetal default, closed):
  [threejs.org/docs/pages/CatmullRomCurve3.html](https://threejs.org/docs/pages/CatmullRomCurve3.html)
- **three.js docs, Curve** (getPoint vs getPointAt):
  [threejs.org/docs/pages/Curve.html](https://threejs.org/docs/pages/Curve.html)
- **fantasi, camera code read:**
  [github.com/irvan-putra/fantasi](https://github.com/irvan-putra/fantasi), `site/v2/app.js`,
  checked 5 Dec 2026
- **stats.js:** [github.com/mrdoob/stats.js](https://github.com/mrdoob/stats.js/)
