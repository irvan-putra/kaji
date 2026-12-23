// Zoom and pan for the diagrams on Kaji pages.
//
// A diagram is drawn once and shown at the width of the column. On a phone that
// makes the labels small, so every figure that holds an inline SVG gets the same
// controls: pinch or the buttons to zoom, drag to pan once zoomed, and Reset to
// go back to the whole diagram. The page keeps scrolling normally when the
// diagram is at its fit size; only a zoomed diagram takes the drag.
//
// Loaded by every page that draws a diagram:
//   <script src="../diagram-zoom.js" defer></script>
(function () {
  "use strict";

  var MIN = 1;
  var MAX = 5;
  var STEP = 1.5;

  function clamp(value, low, high) {
    return Math.min(high, Math.max(low, value));
  }

  function setup(svg) {
    if (svg.closest(".dz") || svg.getAttribute("aria-hidden") === "true")
      return;

    var view = document.createElement("div");
    view.className = "dz-view";
    view.setAttribute("role", "group");
    view.setAttribute("tabindex", "0");
    view.setAttribute(
      "aria-label",
      "Diagram. Pinch or use the buttons to zoom, drag to move it, Reset to see all of it.",
    );
    svg.parentNode.insertBefore(view, svg);
    view.appendChild(svg);

    var bar = document.createElement("div");
    bar.className = "dz-bar";
    bar.innerHTML =
      '<button type="button" data-act="out" aria-label="Zoom out">&minus;</button>' +
      '<span class="dz-level" aria-live="polite">1&times;</span>' +
      '<button type="button" data-act="in" aria-label="Zoom in">+</button>' +
      '<button type="button" data-act="reset">Reset</button>';
    var box = document.createElement("div");
    box.className = "dz";
    view.parentNode.insertBefore(box, view);
    box.appendChild(view);
    box.appendChild(bar);

    var out = bar.querySelector('[data-act="out"]');
    var inn = bar.querySelector('[data-act="in"]');
    var reset = bar.querySelector('[data-act="reset"]');
    var level = bar.querySelector(".dz-level");

    var scale = 1;
    var tx = 0;
    var ty = 0;
    var baseW = 0;
    var baseH = 0;
    var pointers = new Map();
    var gesture = null;

    function measure() {
      var rect = svg.getBoundingClientRect();
      // getBoundingClientRect includes the current transform, so divide it out.
      baseW = rect.width / scale;
      baseH = rect.height / scale;
    }

    function limit() {
      var w = baseW * scale;
      var h = baseH * scale;
      var vw = view.clientWidth;
      var vh = view.clientHeight;
      tx = w <= vw ? (vw - w) / 2 : clamp(tx, vw - w, 0);
      ty = h <= vh ? (vh - h) / 2 : clamp(ty, vh - h, 0);
    }

    function draw() {
      limit();
      svg.style.transform =
        "translate(" + tx + "px," + ty + "px) scale(" + scale + ")";
      level.textContent = Math.round(scale * 100) / 100 + "\u00d7";
      out.disabled = scale <= MIN + 0.001;
      reset.disabled = scale <= MIN + 0.001;
      inn.disabled = scale >= MAX - 0.001;
      box.classList.toggle("is-zoomed", scale > MIN + 0.001);
    }

    function zoomAt(next, cx, cy) {
      var target = clamp(next, MIN, MAX);
      if (Math.abs(target - scale) < 0.0001) return;
      tx = cx - (cx - tx) * (target / scale);
      ty = cy - (cy - ty) * (target / scale);
      scale = target;
      draw();
    }

    function zoomTo(next) {
      zoomAt(next, view.clientWidth / 2, view.clientHeight / 2);
    }

    function apply() {
      scale = MIN;
      tx = 0;
      ty = 0;
      svg.style.transform = "";
      measure();
      draw();
    }

    function point(event) {
      var rect = view.getBoundingClientRect();
      return { x: event.clientX - rect.left, y: event.clientY - rect.top };
    }

    function distance(a, b) {
      return Math.hypot(a.x - b.x, a.y - b.y);
    }

    function middle(a, b) {
      return { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
    }

    view.addEventListener("pointerdown", function (event) {
      if (event.pointerType === "mouse" && event.button !== 0) return;
      view.setPointerCapture(event.pointerId);
      pointers.set(event.pointerId, point(event));
      if (pointers.size === 2) {
        var pts = Array.from(pointers.values());
        gesture = {
          distance: distance(pts[0], pts[1]),
          middle: middle(pts[0], pts[1]),
          scale: scale,
          tx: tx,
          ty: ty,
        };
      } else if (pointers.size === 1) {
        gesture = {
          start: point(event),
          tx: tx,
          ty: ty,
          moved: false,
        };
      }
    });

    view.addEventListener("pointermove", function (event) {
      if (!pointers.has(event.pointerId)) return;
      pointers.set(event.pointerId, point(event));

      if (pointers.size === 2 && gesture && gesture.distance) {
        var pts = Array.from(pointers.values());
        var now = middle(pts[0], pts[1]);
        var next = clamp(
          (gesture.scale * distance(pts[0], pts[1])) / gesture.distance,
          MIN,
          MAX,
        );
        var ratio = next / gesture.scale;
        tx = now.x - (gesture.middle.x - gesture.tx) * ratio;
        ty = now.y - (gesture.middle.y - gesture.ty) * ratio;
        scale = next;
        draw();
        event.preventDefault();
        return;
      }

      if (pointers.size === 1 && gesture && gesture.start && scale > MIN) {
        var here = point(event);
        tx = gesture.tx + (here.x - gesture.start.x);
        ty = gesture.ty + (here.y - gesture.start.y);
        gesture.moved = true;
        view.classList.add("is-panning");
        draw();
        event.preventDefault();
      }
    });

    function release(event) {
      pointers.delete(event.pointerId);
      if (pointers.size < 2) gesture = null;
      if (pointers.size === 1) {
        var left = Array.from(pointers.values())[0];
        gesture = { start: left, tx: tx, ty: ty, moved: false };
      }
      view.classList.remove("is-panning");
    }

    view.addEventListener("pointerup", release);
    view.addEventListener("pointercancel", release);

    view.addEventListener(
      "wheel",
      function (event) {
        if (!event.ctrlKey) return;
        event.preventDefault();
        var here = point(event);
        zoomAt(scale * Math.exp(-event.deltaY * 0.01), here.x, here.y);
      },
      { passive: false },
    );

    view.addEventListener("dblclick", function () {
      zoomTo(scale > MIN + 0.001 ? MIN : 2.5);
    });

    view.addEventListener("keydown", function (event) {
      var keys = {
        "+": function () {
          zoomTo(scale * STEP);
        },
        "=": function () {
          zoomTo(scale * STEP);
        },
        "-": function () {
          zoomTo(scale / STEP);
        },
        0: function () {
          apply();
        },
        ArrowLeft: function () {
          tx += 40;
          draw();
        },
        ArrowRight: function () {
          tx -= 40;
          draw();
        },
        ArrowUp: function () {
          ty += 40;
          draw();
        },
        ArrowDown: function () {
          ty -= 40;
          draw();
        },
      };
      if (keys[event.key]) {
        event.preventDefault();
        keys[event.key]();
      }
    });

    inn.addEventListener("click", function () {
      zoomTo(scale * STEP);
    });
    out.addEventListener("click", function () {
      zoomTo(scale / STEP);
    });
    reset.addEventListener("click", function () {
      apply();
    });

    window.addEventListener("resize", function () {
      measure();
      draw();
    });

    apply();
  }

  function start() {
    // Figures hold the drawn diagrams; a chart can also stand on its own with
    // role="img". Anything smaller than a chart is an icon and stays as it is.
    document
      .querySelectorAll('figure svg, svg[role="img"]')
      .forEach(function (svg) {
        if (svg.getBoundingClientRect().width >= 100) setup(svg);
      });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
