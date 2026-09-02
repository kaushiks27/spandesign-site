"use client";

import { useEffect, useRef, useState } from "react";
// Types only. `three` itself is imported dynamically inside the effect so it
// never enters the main bundle; a type-only import is erased at build time.
import type * as Three from "three";

/**
 * The GetLayers Scene `lens-refraction`, ported into our stack (P-5).
 *
 * WHAT IT IS. A glass lens follows the pointer and refracts two photographic
 * planes. The library's own note is what made it usable here at all: "the scene
 * is two photographic interior planes seen through a glass lens ... re-skinning
 * means replacing the two images, not tinting." So the planes are SPANdesign
 * rooms - Ooghduyne, the room the hero already shows, and Interpolis' backlit
 * stretched wall - built by `directives/checkpoints/p5_tools/build_lens_planes.py`.
 * It is the only Scene of 114 that can carry our own photographs, which is the
 * only reason it clears principle 6.
 *
 * WHAT IS PRESERVED. The contract marks `motion` and `composition` preserve.
 * Every CONFIG value, the camera (fov 15 at z=20), both plane positions and
 * scales, the lens group's 0.25 scale and x-rotation, the depth-weighted
 * parallax and the two exponential dampings are the shipped values. The drei
 * `<Image>` cover shader is carried over verbatim.
 *
 * WHAT WE CHANGED, AND WHY EACH ONE IS OURS TO CHANGE.
 *  - The two images. That is what re-skinning this asset means.
 *  - The clear colour: the scene ships #d8d7d7, we use our own ink, because the
 *    planes do not fill the frame and the uncovered field has to be the hero's
 *    own dark ground for white copy to stay legible over it.
 *  - The UI panel and its localStorage are gone. The source marks that block
 *    removable and it is a design tool, not a site feature.
 *  - three.js is a real dependency and the lens mesh is served from our own
 *    origin. The scene loads three from unpkg and its .glb from
 *    raw.githubusercontent.com; neither belongs on a client's production site.
 *    The mesh was de-DRACO'd at build time, which drops a 279 KB wasm decoder
 *    plus a 57 KB wrapper in exchange for 143 KB of geometry that gzips to 57.
 *  - Reduced motion and pointer gating, below. The scene ships neither, and
 *    both are non-negotiable here.
 *
 * WHY IT DOES NOT MOUNT EVERYWHERE. Three gates, all of them deliberate:
 *  - `prefers-reduced-motion`: the scene has no handling of its own, and a
 *    WebGL rAF loop is not covered by the global CSS rule in globals.css. The
 *    scene simply never starts, and the poster is the hero - the same choice
 *    L6 made for the hero video, where the poster replaces it rather than
 *    pausing it.
 *  - A fine pointer: "the lens follows the pointer, and that IS the
 *    interaction." On a touch screen there is no pointer, so the lens would sit
 *    motionless in the middle of the frame - the scene's own interaction,
 *    absent. A still photograph is better than a broken interaction.
 *  - >= 1024px: matches the scrim breakpoint, and keeps three.js off the
 *    viewport where the Lighthouse number is taken and where the copy spans
 *    almost the whole width anyway.
 *
 * On every other device this component renders nothing at all and the poster
 * underneath is the hero, exactly as it is today.
 */

const CONFIG = {
  transmission: 1,
  roughness: 0,
  thickness: 1.5,
  ior: 1.2,
  anisotropy: 0.1,
  dispersion: 2.0,
  lensColor: "#ffffff",
  attenuationColor: "#ffffff",
  parallax: 0.18,
  parallaxDamping: 0.25,
  lensDamping: 0.15,
} as const;

/** The hero's own ground, so the field the planes do not cover is not a grey box. */
const CLEAR = "#1d1d1b";

const PLANE_LEFT = "/hero/lens/plane-left.jpg";
const PLANE_RIGHT = "/hero/lens/plane-right.jpg";
const LENS_MESH = "/hero/lens/lens.glb";

/** drei's <Image> shader, ported verbatim: draws a texture "cover". */
const IMAGE_VERT = /* glsl */ `
  varying vec2 vUv;
  void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`;

const IMAGE_FRAG = /* glsl */ `
  uniform sampler2D map;
  uniform vec2 scale;
  uniform vec2 imageBounds;
  uniform float zoom;
  uniform float grayscale;
  uniform float opacity;
  uniform float radius;      // corner radius, 0 = square, 1 = a circle
  varying vec2 vUv;
  const vec3 luma = vec3(0.299, 0.587, 0.114);
  vec2 aspect(vec2 size) { return size / min(size.x, size.y); }
  void main() {
    vec2 s = aspect(scale);
    vec2 i = aspect(imageBounds);
    float rs = s.x / s.y;
    float ri = i.x / i.y;
    vec2 newSize = rs < ri ? vec2(i.x * s.y / i.y, s.y) : vec2(s.x, i.y * s.x / i.x);
    vec2 offset = (rs < ri
      ? vec2((newSize.x - s.x) / 2.0, 0.0)
      : vec2(0.0, (newSize.y - s.y) / 2.0)) / newSize;
    vec2 uv = vUv * s / newSize + offset;
    vec2 zUv = (uv - vec2(0.5)) / zoom + vec2(0.5);
    vec4 tex = texture2D(map, zUv);
    float g = dot(tex.rgb, luma);
    tex.rgb = mix(tex.rgb, vec3(g), grayscale);

    // Rounded corners by DISCARD, not by transparency. three builds the
    // transmission render target from the OPAQUE objects only, so a transparent
    // plane is invisible to the lens and the glass refracts straight past it to
    // whatever sits behind - which is exactly the bug this replaced. Discarding
    // keeps the card opaque, so the lens still reads it, at the cost of a little
    // aliasing on the corner arcs.
    if (radius > 0.0) {
      vec2 pc = abs(vUv - 0.5) * 2.0 - (1.0 - radius);
      float d = length(max(pc, 0.0)) + min(max(pc.x, pc.y), 0.0) - radius;
      if (d > 0.0) discard;
    }
    gl_FragColor = vec4(tex.rgb, tex.a * opacity);
  }`;

function canRun(): boolean {
  if (typeof window === "undefined") return false;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return false;
  if (!window.matchMedia("(hover: hover) and (pointer: fine)").matches) return false;
  if (!window.matchMedia("(min-width: 1024px)").matches) return false;
  try {
    const c = document.createElement("canvas");
    if (!c.getContext("webgl2") && !c.getContext("webgl")) return false;
  } catch {
    return false;
  }
  return true;
}

export function HeroLens() {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  /**
   * Only ever set from an async callback - a texture finishing, or the visitor
   * changing their motion preference. There is deliberately no `mounted` state:
   * setting one synchronously in an effect body is a cascading render, so the
   * gate lives entirely inside the effect and the canvas is always in the DOM,
   * transparent and inert until the scene has something to show.
   */
  const [ready, setReady] = useState(false);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    // Every branch of this is a client-only media query, so it cannot run during
    // render: a server render must always produce the poster-only hero.
    if (!canRun()) return;

    let disposed = false;
    let frame = 0;
    let cleanupScene: (() => void) | null = null;

    // A visitor can turn reduced motion on with the page open. Tear the scene
    // down rather than leaving a shader running behind their back, and fade the
    // canvas out so the poster underneath becomes the hero again.
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
    const onReduceChange = () => {
      if (!reduce.matches) return;
      disposed = true;
      cancelAnimationFrame(frame);
      cleanupScene?.();
      cleanupScene = null;
      setReady(false);
    };
    reduce.addEventListener("change", onReduceChange);

    /**
     * Nothing loads until a pointer actually moves.
     *
     * Parsing three.js is 290 ms of main-thread blocking, and on the deployed
     * page that alone took desktop Lighthouse from the high nineties to 85.
     * The scene's own contract says "the lens follows the pointer, and that IS
     * the interaction", so before the first pointer movement there is nothing
     * to show and no reason to have paid for it. An idle fallback with a long
     * timeout still starts it for someone who only ever scrolls, late enough to
     * be past the blocking-time window.
     */
    let started = false;
    const start = () => {
      if (started || disposed) return;
      started = true;
      window.removeEventListener("pointermove", start);
      void boot(canvas);
    };
    window.addEventListener("pointermove", start, { passive: true });
    const hasIdle = typeof window.requestIdleCallback === "function";
    const idle: number = hasIdle
      ? window.requestIdleCallback(start, { timeout: 3000 })
      : window.setTimeout(start, 3000);

    async function boot(canvas: HTMLCanvasElement) {
      const THREE = await import("three");
      const { GLTFLoader } = await import("three/examples/jsm/loaders/GLTFLoader.js");
      if (disposed) return;

      const host = canvas.parentElement;
      if (!host) return;
      const box = () => host.getBoundingClientRect();

      const renderer = new THREE.WebGLRenderer({
        canvas,
        antialias: true,
        powerPreference: "high-performance",
      });
      renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
      renderer.outputColorSpace = THREE.SRGBColorSpace;
      renderer.toneMapping = THREE.ACESFilmicToneMapping;

      const scene = new THREE.Scene();
      scene.background = new THREE.Color(CLEAR);

      const { width: w0, height: h0 } = box();
      const camera = new THREE.PerspectiveCamera(15, w0 / h0, 0.1, 100);
      camera.position.set(0, 0, 20);
      scene.add(camera);

      function viewportAt(zPlane: number) {
        const dist = camera.position.z - zPlane;
        const height = 2 * Math.tan(((camera.fov * Math.PI) / 180) / 2) * dist;
        return { width: height * camera.aspect, height };
      }

      const texLoader = new THREE.TextureLoader();
      const disposables: { dispose: () => void }[] = [];

      function makeImage(
        url: string,
        position: [number, number, number],
        scale: [number, number] | number,
        radius = 0,
      ) {
        const sx = Array.isArray(scale) ? scale[0] : scale;
        const sy = Array.isArray(scale) ? scale[1] : scale;
        const uniforms = {
          map: { value: null as unknown },
          scale: { value: new THREE.Vector2(sx, sy) },
          imageBounds: { value: new THREE.Vector2(1, 1) },
          zoom: { value: 1 },
          grayscale: { value: 0 },
          opacity: { value: 1 },
          radius: { value: radius },
        };
        const mat = new THREE.ShaderMaterial({
          uniforms: uniforms as never,
          vertexShader: IMAGE_VERT,
          fragmentShader: IMAGE_FRAG,
          transparent: false,
        });
        const geo = new THREE.PlaneGeometry(1, 1);
        const mesh = new THREE.Mesh(geo, mat);
        mesh.scale.set(sx, sy, 1);
        mesh.position.set(position[0], position[1], position[2]);
        disposables.push(geo, mat);
        texLoader.load(url, (t) => {
          if (disposed) {
            t.dispose();
            return;
          }
          t.colorSpace = THREE.SRGBColorSpace;
          uniforms.map.value = t;
          uniforms.imageBounds.value.set(t.image.width, t.image.height);
          disposables.push(t);
          setReady(true);
        });
        mesh.userData.uniforms = uniforms;
        return mesh;
      }

      /**
       * The one deliberate departure from the scene's composition.
       *
       * It ships the back plane at 4 x viewportAt(0).height, which is an island
       * in the middle of a full-screen canvas. Our hero is a wide, short band,
       * so that left bare ground either side of it and a hard vertical edge
       * where it stopped. So the back plane covers the frame instead, oversized
       * by BLEED to hide its own parallax drift, and recomputed on resize
       * because a world-space plane does not follow a changing viewport.
       * The floating card keeps its shipped 3 x 3 and gains a corner radius.
       */
      const BLEED = 1.12;
      function backPlaneSize(): [number, number] {
        const vp = viewportAt(0);
        return [vp.width * BLEED, vp.height * BLEED];
      }

      const images = new THREE.Group();
      const back = makeImage(PLANE_LEFT, [0, 0, 0], backPlaneSize());
      const meshes = [back, makeImage(PLANE_RIGHT, [2, 0, 3], 3, 0.06)];
      const bases = meshes.map((m) => m.position.clone());
      meshes.forEach((m) => images.add(m));
      scene.add(images);

      const lens = new THREE.Group();
      lens.scale.setScalar(0.25);
      lens.rotation.x = Math.PI / 2;
      scene.add(lens);

      const lensMaterial = new THREE.MeshPhysicalMaterial({
        transmission: CONFIG.transmission,
        roughness: CONFIG.roughness,
        thickness: CONFIG.thickness,
        ior: CONFIG.ior,
        metalness: 0,
        anisotropy: CONFIG.anisotropy,
        dispersion: CONFIG.dispersion,
        attenuationColor: new THREE.Color(CONFIG.attenuationColor),
        color: new THREE.Color(CONFIG.lensColor),
      });
      disposables.push(lensMaterial);

      new GLTFLoader().load(
        LENS_MESH,
        (gltf) => {
          if (disposed) return;
          let geo: Three.BufferGeometry | null = null;
          gltf.scene.traverse((o) => {
            const m = o as Three.Mesh;
            if (m.isMesh && !geo) geo = m.geometry;
          });
          if (geo) {
            disposables.push(geo);
            lens.add(new THREE.Mesh(geo, lensMaterial));
          }
        },
        undefined,
        // Without the lens this is just two photographs, which is a poorer hero
        // but not a broken one, so it fails quietly rather than blanking.
        () => {},
      );

      const pointer = new THREE.Vector2(0, 0);
      const onPointer = (e: PointerEvent) => {
        const b = box();
        pointer.x = ((e.clientX - b.left) / b.width) * 2 - 1;
        pointer.y = -((e.clientY - b.top) / b.height) * 2 + 1;
      };
      window.addEventListener("pointermove", onPointer, { passive: true });

      const par = new THREE.Vector2(0, 0);
      const lensTarget = new THREE.Vector3();
      let prevT = performance.now() / 1000;

      function resize() {
        const b = box();
        renderer.setSize(b.width, b.height, false);
        camera.aspect = b.width / b.height;
        camera.updateProjectionMatrix();
        // The back plane is measured in world units against a viewport that
        // just changed, so it has to be re-measured or it stops covering.
        const [bw, bh] = backPlaneSize();
        back.scale.set(bw, bh, 1);
        const u = back.userData.uniforms as { scale: { value: { set: (x: number, y: number) => void } } };
        u.scale.value.set(bw, bh);
      }
      const ro = new ResizeObserver(resize);
      ro.observe(host);
      resize();

      function render() {
        frame = requestAnimationFrame(render);
        const now = performance.now() / 1000;
        const dt = Math.min(0.1, now - prevT);
        prevT = now;

        const pe = 1 - Math.exp(-dt / CONFIG.parallaxDamping);
        par.x += (pointer.x - par.x) * pe;
        par.y += (pointer.y - par.y) * pe;
        meshes.forEach((m, i) => {
          const weight = 1 + bases[i].z * 0.35;
          m.position.x = bases[i].x + par.x * CONFIG.parallax * weight;
          m.position.y = bases[i].y + par.y * CONFIG.parallax * weight;
        });

        const lvp = viewportAt(15);
        lensTarget.set((pointer.x * lvp.width) / 2, (pointer.y * lvp.height) / 2, 15);
        const a = 1 - Math.exp(-dt / CONFIG.lensDamping);
        lens.position.lerp(lensTarget, a);

        renderer.render(scene, camera);
      }
      render();

      cleanupScene = () => {
        cancelAnimationFrame(frame);
        window.removeEventListener("pointermove", onPointer);
        ro.disconnect();
        disposables.forEach((d) => d.dispose());
        renderer.dispose();
      };
    }

    return () => {
      disposed = true;
      cancelAnimationFrame(frame);
      window.removeEventListener("pointermove", start);
      if (hasIdle) window.cancelIdleCallback(idle);
      else window.clearTimeout(idle);
      reduce.removeEventListener("change", onReduceChange);
      cleanupScene?.();
    };
  }, []);

  return (
    <canvas
      ref={canvasRef}
      aria-hidden="true"
      /* pointer-events-none because it covers the poster: an inert canvas must
         never eat a click meant for the hero. */
      className="pointer-events-none absolute inset-0 h-full w-full transition-opacity duration-[var(--dur-slow)] ease-[var(--ease-out)]"
      style={{ opacity: ready ? 1 : 0 }}
    />
  );
}
