# Motion upgrade reference: https://youtu.be/exJn2LHEk0I (studied 14 Dec 2026)

Breakdown by Gemini (gemini-3.8-flash) watching the video through the API; model summary, not exact. Below it: what we can recreate and with which HyperFrames registry item (`npx hyperframes catalog/add`, free, local).

## What we can recreate (all in our HTML + GSAP pipeline, no paid tools)

| Technique in the video | Our current kit | Upgrade source |
|---|---|---|
| Spring-overshoot card pop (back.out, 5-10% overshoot) | have (pop cards) | tune easing: back.out(1.6-2) |
| Layered card shadows + 3D tilt / float | flat cards | `tilt-card`, `split-tilt-cards`, demo in hf/motion-v2 |
| Rolling digit ticker (masked columns) | count-up text only | `number-wheel`, `count-up`, demo |
| Red pen circle / highlighter draw-on | Vox boards (partial) | `svg-stroke-trace`, `yt-circle-pointer`, `svg-mask-reveal` |
| Dashed path + travelling dot (pipelines) | none | `arc-motion-path`, `onboarding-stepper-flow`, demo |
| VS slam + camera shake on impacts | none | `headline-slam`, `camera-shake`, `char-slam-explode`, demo |
| Split-screen / directional wipes | basic wipes | `comparison-split`, `directional-wipe`, `chromatic-aberration-wipe` |
| Slow camera push + parallax layers | static | `push-in`, `camera-rig-depth-stack`, `parallax-zoom`, demo |
| Light sweep / shine on cards | none | `shimmer-sweep`, `light-sweep-pass`, `light-leak` |
| Particle text reveal / dissolve | none | `particle-text-dissolve`, `particle-image-reveal`, `code-particle-assemble` |
| Cursor clicks on UI | have (agent-cursor) | keep |
| Chrome / 3D objects (Three.js) | none | blocks `chrome-orb`, `liquid-metal`, `extruded-logo` (hard; use sparingly) |
| Full 3D character fights | not feasible in our pipeline | skip (needs Blender/real 3D) |

## Rules to adopt (the "premium" feel)
1. Never a static frame: ambient float (y ±6-10 px, 2.5 s sine yoyo) or slow camera push on every scene.
2. Every number rolls (digit wheels), never appears static.
3. Highlights draw on (stroke-dashoffset), never fade in.
4. Impacts (scores, VS, big reveals) get a 0.2-0.25 s camera shake + sub-bass hit.
5. Text pops land 80-120 ms BEFORE the spoken word.
6. Layered shadows: soft ambient (40-60 px blur) + crisp contact (8 px).
7. 2.5D parallax: background 0.1x, mid 0.4x, foreground 1x.

---

Here is a comprehensive motion graphics and technical animation breakdown of the video.

> **Topic Summary:** A head-to-head motion graphics benchmark evaluating OpenAI’s GPT-6.3 Astra against Anthropic’s Claude Opus 5.5 across showreels, Vox-style explainers, SaaS launch clips, and 3D fight scenes.

---

### 1. Overall Art Direction & Visual Style

* **Backgrounds & Environments:**
  * **Core Explainer Canvas:** Deep royal-to-cerulean blue gradient vignette (`#0C4A9E` at center/top to `#06285C` at periphery) overlaid with a soft vertical caustic/light-shaft animation and faint grid lines (`rgba(255, 255, 255, 0.08)`).
  * **Editorial Vox Canvas:** Textured off-white/cream paper card stock (`#F4F1EA` to `#EBE6DC`) with subtle paper grain noise and slight edge vignetting.
  * **Tech/App Theme:** Dark matte dashboard (`#0F1115` to `#161922`) with glowing neon accents (`#00F2FF`, `#FF5500`, `#7B2CBF`).
* **Color Palette (Hex Guesses):**
  * Primary Canvas Blue: `#0B4DA2`
  * Secondary Canvas Dark Blue: `#062758`
  * OpenAI / Astra Mint Teal: `#10A37F` / `#00D29D`
  * Anthropic / Claude Coral Terra-Cotta: `#D96B43` / `#E05A32`
  * Neutral Card White: `#FFFFFF` / Off-White Card: `#F9FAFB`
  * Dark Mode Surfaces: `#0D0F12`, `#1A1D24`
  * Text Primary: `#111827` (Dark), `#F9FAFB` (Light)
  * Accent Highlight Yellow: `#FFE500` / `#FFC72C`
* **Typography:**
  * **Headings / Kinetic Display:** Geometric Grotesk with tight letter-spacing (Inter / SF Pro Display / Plus Jakarta Sans bold/heavy, tracking -0.02em to -0.04em).
  * **Vox / Editorial Titles:** High-contrast Transitional/Didone Serif (Playfair Display / Freight Display / Bodoni) in bold and italics.
  * **Body / UI Labels:** Clean sans-serif (Inter / Roboto Mono for code/stats), medium weight, crisp contrast.
* **Texture & Materials:**
  * Matte floating UI cards with multi-layered dropshadows: `box-shadow: 0 10px 30px -5px rgba(0, 15, 50, 0.25), 0 4px 6px -2px rgba(0, 0, 0, 0.05);`
  * Rounded corners (`border-radius: 16px` to `24px` on cards; `9999px` on pills/chips).
  * Frosted glass / subtle backdrop blur (`backdrop-filter: blur(16px)`).
  * Paper cutouts with subtle directional inner shadows and paper-edge micro-bevels.
* **Lighting & Dimensions:**
  * Combination of clean 2.5D card stacking (isometric/orthographic parallax) and true hardware-accelerated 3D (WebGL / Three.js) with dynamic bloom, volumetric god-rays, metallic anisotropic roughness, and specular sheen.

---

### 2. Timestamped Shot List

| Timestamp | Visual Elements & Layout | Entrance / Exit Dynamics | Camera Motion | Transition Type |
|---|---|---|---|---|
| **00:00 - 00:06** | 12-cell dynamic video matrix grid featuring 3D loops and motion design clips. Central OpenAI logo badge pops over the grid. GPT-6.3 Astra badge expands horizontally with 5 3D avatar emoji heads popping below. | Central badge springs up (`scale: 0 -> 1.08 -> 1.0`, back-out easing, 0.45s). Row of avatars cascade in with staggered spring pop (`stagger: 0.06s`). | Slow continuous camera push-in (`z: 0 -> 120px`). | Seamless UI transformation / hard cut on beat. |
| **00:07 - 00:15** | 4-quadrant grid showing video clips (burning port, blooming flower, Saturn ring, wireframe torus). Center label transitions to tweet mockup + full screen video inset. | Quadrant cards scale down slightly into a split 50/50 comparison; X/Twitter post slides in from left (`x: -60px -> 0`, opacity 0 -> 1, 0.4s). | Subtle tilt and drift on the embedded player window. | Direct match cut to full-width card. |
| **00:16 - 00:30** | Notepad mockup with animated bar chart stacks comparing Astra vs. Opus 5.5 per-token and per-task costs. Floating pencil writes headlines. | Cards flip/dock side by side; bar graphs grow vertically (`scaleY: 0 -> 1`, `transform-origin: bottom`, bounce overshoot, 0.6s). Floating badge pops. | Parallax shift left-to-right as comparison toggles. | Smooth morph of notepad elements into balance scale. |
| **00:31 - 00:37** | Brass balance scale with OpenAI and Anthropic icons in hanging pans. Question mark rotates above. Creator avatar icon with 4 capability chips (Slate, Camera, Palette, Pencil). | Scale pivots with dynamic easing (`rotation: 0 -> -6deg -> 4deg -> 0deg`). Creator chips pop radially outward from center avatar. | Direct frontal framing, slight micro-zoom. | Zoom-wipe into split vs screen. |
| **00:38 - 00:46** | Split-screen vs duel card (Green vs Orange). GPT-6.3 Astra vs. Claude Opus 5.5 badges with 3D “VS” emblem popping in center. | Cards slide in from left and right edges (`x: ±100px -> 0`, expo-out, 0.5s); center VS badge drops with a heavy scale slam. | Dynamic screen shake on VS collision. | Horizontal wipe to scorecard UI. |
| **00:47 - 00:59** | 4-round scoreboard interface with 4 preview pill buttons. Model logos anchor top left/right. Metric scales rebalance. | Round list items cascade in (`stagger: 0.08s`, `y: 20px -> 0`). Score counter numbers roll up. | Centered static framing with micro-glides. | Bold text flash / snap zoom: *"Let's get into it!"* |
| **01:00 - 01:18** | **Round 1 Title:** "Motion design showreel". Terminal / Prompt input card appears in center: "make a dynamic 15-second motion graphics video...". Text types out automatically. | Card scales up from depth; text reveals with character typing simulation; prompt tags slide down into active state. | Camera pans down following cursor path. | Match-cut to dual workspace screen. |
| **01:19 - 01:46** | Feature badges (Typography, Color palette, Easing curve, Layout grid) float over white platform. Interface toggle showing both model environments running prompts. | Feature badges float and bob with independent sin-wave math; interface menus expand vertically (`height: 0 -> auto`). | Left-to-right pan between AI terminal panels. | Hard cut on render completion. |
| **01:47 - 02:14** | **GPT-6.3 Astra Showreel Playback:** Chrome torus, kinetic "IMPULSE", "FASTER" runner, blooming dahlia, vinyl record, vector tunnel, chrome knot, "Codex" logo. | High-energy kinetic cuts (every 0.8s - 1.2s), match-cuts on screen wipes, scale pops, and rotational snaps. | Dynamic 3D orbital camera, whip pans, zoom punches. | Seamless kinetic cut into Claude intro card. |
| **02:15 - 02:30** | **Claude Opus 5.5 Showreel Playback:** Monochromatic kinetic title, orange checkerboard, isometric 3D voxel chart, animated data bar chart, particle point-cloud "CLAUDE" reveal. | Precise mechanical transitions, frame wipes, grid cascades, particle disintegration. | Frontal camera, isometric grid snap, subtle camera zooms. | Side-by-side card docking animation. |
| **02:31 - 03:45** | Side-by-side analytical breakdown. Highlight boxes trace typography, character rigs, 3D knot chrome reflections, and isometric bar limitations. Round 1 score updates to 1 - 0. | Callout boxes scale in with dashed border stroke animation; checkmarks stamp down (`scale: 1.4 -> 1.0`, 0.25s). Score increments with roll counter. | Camera pans horizontally between left and right model frames. | Morph into cost breakdown interface. |
| **03:46 - 04:22** | Pricing & Token Consumption Tier Calculator. Showing $200 tier usage cards (0.1% vs 0.12%) cascading down to $100 and $20 tier recalculations. | Usage cards push down from top, progress bars animate horizontally (`width: 0% -> target%`), multiplier tags badge-in. | Focused push on percentage decimals. | Round 2 scoreboard banner transition. |
| **04:23 - 04:54** | **Round 2 Title:** "Vox-style documentary". Topic card: "Why no country owns Antarctica." Target constraints pill (25-30s, ElevenLabs MCP). | Pills pop in with overshoot; prompt card drops down; workflow step cards sequence across screen horizontally. | Subtle camera drift on z-axis. | UI dissolve into prompt execution. |
| **04:55 - 05:39** | Step-by-step pipeline graphic: Research -> Images -> Audio -> Script -> Animate. Autopilot toggle switch toggles to ON with green glowing pill. | Icons connect with animated dashed paths (`stroke-dashoffset` animation); toggle switch slides right with thumb bounce. | Dolly shot along the assembly line. | Hard cut into Astra Vox documentary clip. |
| **05:40 - 06:14** | **Astra Vox Video Playback:** Rotating vector map of Antarctica with highlighted treaty slices, historic photo cutouts, 1959 circled in red pen, animated Antarctic Treaty paper, orange research base in 3D parallax. | Cutout photos drop with paper physics; red grease-pencil circle draws around 1959; yellow text highlighter sweeps across treaty clause. | Smooth continuous 2.5D camera zoom and pan across paper texture. | Analytical review card popup. |
| **06:15 - 06:54** | Astra analysis: Highlights the standard default font flaw on "Who owns it?" vs. praise for keyframed flag and base elevation sequence. | Flaw pin stamps down with red badge; timeline scrubber bar visualizes 2-3 hours of human keyframes as diamond keyframe ticks. | Pan across synthetic timeline UI. | Cut to Claude Opus 5.5 Vox video. |
| **06:55 - 07:28** | **Opus 5.5 Vox Video Playback:** Circle map comparing US/Mexico size to Antarctica, pie slices of claiming nations, historic B&W photo, red prohibition stamps, cutout polar explorer. | Paper slides, stamp drops with camera shake, cutouts translate along x/y planes. | Rotational camera following pie slice markers. | Side-by-side comparison cards. |
| **07:29 - 08:40** | Direct side-by-side critique of Vox videos. Texture quality comparison, animation complexity, script comparison. Round 2 score updates: 2 - 0. | Comparison cards slide to center; score card flips 2 - 0 with numeric roll. | Center focus, slight push on scorecard. | Snap cut to Round 3 title card. |
| **08:41 - 09:54** | **Round 3 Title:** "SaaS launch video". Topic explanation with value badges ($1,000 - $2,000 market cost), OpenAI launch video reference tweets, prompt setup. | Rocket icon launches with particle dust trail; pricing bills pop out from cash pouch icon; prompt card expands. | Dynamic camera tilt following rocket ascent. | Match cut into video player window. |
| **09:55 - 10:21** | **Astra SaaS Video Playback:** "What does a sketch sound like?", 3D chrome audio visualizer ribbon, audio waveform, code editor split, mobile + desktop responsive UI mockup, final audio bloom. | Fast dynamic typography drops; split-screen wipes; interactive cursor clicks play button; 3D ribbon pulses to waveform. | Camera pulls back from macro code to full desktop mockup; rapid zoom into visualizer. | Review breakdown transition. |
| **10:22 - 11:15** | SaaS critique: Astra praised for UI/3D flow, but criticized for cluttered 2D sound visualizer rings over 3D mesh. Workflow expansion diagram showing 10x capability multiplier. | Red dashed boxes highlight visualizer clashing; multiplier bar expands with glowing green fill (`scaleX: 0.1 -> 1.0`). | Pan across design system cards. | Transition to Claude SaaS video. |
| **11:16 - 11:40** | **Opus 5.5 SaaS Video Playback:** Sunset horizon aesthetic, line count ticker ("680,000 lines of code"), dashboard code migration UI check-off, performance metrics. | Number counter spins up rapidly; sunset sky band shifts color; UI task list items check off sequentially. | Slow horizontal drift across the horizon line. | Split screen side-by-side review. |
| **11:41 - 12:38** | Critique: Opus is aesthetically consistent but too static/boring for a launch film. Astra wins Round 3 (Score 3 - 0). Cost analysis cards display. | Round 3 score counter rolls to 3; cost cards update with usage stats. | Slight z-axis dolly out. | Snap into Round 4 title card. |
| **12:39 - 13:55** | **Community / Sponsor Pitch Interlude:** RandomAI School community showcase, product card carousels, plugin and toolkit downloads, feature grid. | Cards peel off deck; modular kit covers fan out in 3D perspective; download button triggers glowing click pulse. | Horizontal carousel scroll with 3D cover-flow perspective. | White screen flash wipe to Round 4. |
| **13:56 - 14:49** | **Round 4 Title:** "3D fight". Character design reference cards (Claude cloud agent vs. Codex orange box agent). Three.js vs Blender speed comparison bar. | Boxing glove badge punches screen; 2D reference sprites extrude into 3D isometric representation. | Side-to-side comparison sweep. | Cut to Claude Opus 3D fight render. |
| **14:50 - 15:21** | **Opus 5.5 3D Fight Playback:** Rainy cyberpunk rooftop, neon "OPEN" sign, Claude cloud shoots lightning at Codex orange cube, Codex smashes cloud into floor, task complete. | Rain particle system; emissive sparks; rigid-body collision simulations; dynamic lighting reflections on puddles. | Low-angle tracking shots, aerial over-the-shoulder cuts. | Cut to Astra 3D fight render. |
| **15:22 - 15:56** | **Astra 3D Fight Playback:** High-tech neon battle arena, robotic punch extensions, plasma blasts, shield deflections, acrobatic flips, high-contrast bloom. | Character limbs translate with fast mechanical tweening; plasma energy rings expand (`scale: 0.2 -> 2.5`); arena lighting shifts from blue to red. | Fast cinematic orbit, snap zooms on heavy punch impacts, slow-motion hit stops. | Side-by-side split screen. |
| **15:57 - 16:35** | 3D fight critique: Astra dramatically outperforms Claude in lighting, character articulation, and camera fluidity. Final score updates: 4 - 0. | Bold "KNOCKOUT" graphic drops with heavy camera shake; checkmarks slam onto Astra column. | Direct frontal shot on scoreboard. | Final conclusion montage. |
| **16:36 - 17:11** | Winner summary: OpenAI crown animation, race track progress bar showing OpenAI pulling ahead of Anthropic. Thanks for watching & subscribe CTA. | Crown drops onto OpenAI logo (`y: -50px -> 0`, bounce); racecar markers accelerate across track line; subscribe button clicks with finger cursor. | Camera zooms in gently on winner badge. | Fade to dark red patterned background. |

---

### 3. Reusable Motion Graphics Techniques Catalogue

```
+----------------------------------------------------------------------------------------------------+
| Technique & Visual Appearance       | Frequency  | Dev Difficulty | Suggested Web Stack / Libs     |
+----------------------------------------------------------------------------------------------------+
| 1. Spring-Overshoot Card Pop        | ~40 times  | Easy           | GSAP (ease: "back.out(1.7)")   |
|    Card scales 0.8 -> 1.05 -> 1.0   |            |                | CSS transform: matrix3d        |
|    with subtle opacity fade.        |            |                |                                |
+----------------------------------------------------------------------------------------------------+
| 2. Kinetic Number Rolling Ticker    | ~12 times  | Medium         | GSAP Counter plugin or         |
|    Digits roll vertically inside an |            |                | CSS translateY overflow:hidden |
|    inline masked overflow container |            |                | with staggered column tweens   |
+----------------------------------------------------------------------------------------------------+
| 3. Grease-Pencil / Highlighter Draw | ~8 times   | Easy-Medium    | SVG stroke-dasharray &         |
|    Freehand red ellipse and yellow  |            |                | stroke-dashoffset via GSAP     |
|    marker rectangular bar reveal.   |            |                | DrawSVGPlugin                  |
+----------------------------------------------------------------------------------------------------+
| 4. Vox Papercut / Jitter Animation  | ~15 times  | Medium         | CSS Paper drop-shadow + GSAP   |
|    Photographic cutout floating on  |            |                | stepped wiggle (rough/stepped  |
|    textured paper with drop shadow. |            |                | ease: 12-15 fps emulation)     |
+----------------------------------------------------------------------------------------------------+
| 5. Autopilot Animated Signal Path   | ~6 times   | Easy           | SVG <path> with animated       |
|    Dashed line pulsing between      |            |                | strokeDashoffset and circle    |
|    nodes with travel particles.     |            |                | moving along MotionPathPlugin  |
+----------------------------------------------------------------------------------------------------+
| 6. 3D Floating Isometric Card Tilt  | ~25 times  | Medium         | Three.js Plane / CSS3D         |
|    Cards rotate slightly on X/Y axes|            |                | perspective: 1200px with       |
|    with mouse/camera parallax.      |            |                | transform: rotateX() rotateY() |
+----------------------------------------------------------------------------------------------------+
| 7. Responsive Device Morph Mockup   | ~4 times   | Medium-Hard    | GSAP Flip plugin / morphing    |
|    Desktop UI card smoothly shrinks |            |                | SVG viewbox & CSS flex bounds  |
|    and reorganizes into Mobile UI.  |            |                | from aspect 16:9 to 9:16       |
+----------------------------------------------------------------------------------------------------+
| 8. Three.js Volumetric Arena / Mesh | ~6 times   | Hard           | Three.js / WebGL with GLTF/    |
|    Chrome iridescent meshes, neon   |            |                | PBR materials, post-processing |
|    arena lights, floor reflections. |            |                | UnrealBloomPass, WebGLRenderer |
+----------------------------------------------------------------------------------------------------+
| 9. Cursor Interaction Simulation    | ~10 times  | Easy           | SVG cursor graphic tweening x/y|
|    Pointer glides to button, scales |            |                | with quick scale(0.85) tap on  |
|    down to 0.85 on click, pops chip |            |                | click target timestamp         |
+----------------------------------------------------------------------------------------------------+
| 10. Split-Screen Match Wipe         | ~14 times  | Medium         | CSS clip-path: inset() or      |
|    Divider line travels across      |            |                | polygon() driven by GSAP       |
|    screen revealing adjacent video. |            |                | scrubbing along with audio hit |
+----------------------------------------------------------------------------------------------------+
```

---

### 4. Audio-Visual Sound Design Sync Points

* **Whooshes (High-pass filtered white noise swoosh):** Accompany every card entrance, camera slide, and split-screen swipe (e.g., at `00:38` on VS card clash, `04:24` on Round 2 banner).
* **UI Pops & Woody Plucks (Short 80-120ms organic pops):** Trigger on avatar head drops (`00:04`), floating metric badges (`01:23`), and prompt checklist tags (`05:07`).
* **Mechanical Camera Click & Tape Rips:** Synced to paper cutout drops in Vox segments (`05:58`, `07:12`) and timeline keyframe placement graphics (`06:44`).
* **Deep Impact Sub-Bass Thuds / Hits:** Accompany the "VS" emblem landing (`00:43`), the "KNOCKOUT" punch title (`16:41`), and major round score updates (`03:42`, `08:18`).
* **Electric Zap / Plasma Synth Bursts:** Synced with the 3D fighting robot lasers and shield deflections (`15:08`, `15:36`, `15:48`).
* **Marker Squeak / Pen Draw:** Synced tightly with the red circle around "1959" (`05:58`) and the yellow highlight on Article IV (`06:05`).

---

### 5. Pacing, Rhythm & Narration Timing

* **Average Shot Duration:** 
  * Explainer commentary / UI sections: **2.5 to 3.5 seconds** per visual state.
  * Showreel & 3D video playback inserts: **0.8 to 1.5 seconds** per cut.
* **Micro-Movement Continuity:** There is never a static frame. When cards are at rest, they feature continuous ambient float loops (`y: "+=6px"`, `yoyo: true`, `duration: 2.5s`, `ease: "sine.inOut"`), or background caustics drift endlessly.
* **Narration Synchronization:**
  * Keyword Pop-ins: Text words drop into badges or scale up *exactly* on the spoken syllable (e.g., when the narrator says "twice as much" at `00:19`, the `2x` pill pops on the exact phoneme "twice").
  * Reading Lead-time: Text captions and titles lead the narration by roughly **80ms to 120ms**, allowing the viewer’s eye to register the word right as it is heard.

---

### 6. Top 10 Techniques Giving This Video Its Premium Feel

1. **Multi-Stage Spring/Overshoot Dynamics:** Nothing stops abruptly; elements use elastic or back-out easing (`back.out(1.4)` to `back.out(2)`) with a 5-10% scale overshoot before settling.
2. **Layered Card Elevation & Multi-Tier Dropshadows:** Combining deep soft ambient shadows (`blur: 40px`, opacity 0.2) with crisp directional contact shadows (`blur: 8px`, `y: 4px`, opacity 0.1) creates tangible depth.
3. **Interactive Cursor Simulation:** The cursor feels physically weighted, easing in with bezier deceleration, compressing down on click, and triggering immediate element reaction.
4. **Clean 2.5D Camera Parallax:** Foreground cards, midground content, and background gradient caustics translate at different speeds (`speed factors: 1.0, 0.4, 0.1`), producing pseudo-3D parallax without heavy 3D rendering.
5. **Procedural Vector Draw-Ins:** SVG paths for highlight markers, underlines, connecting arrows, and focus boxes draw sequentially using dash offset rather than fading in.
6. **Tactile Papercraft Mixed with Ultra-Modern UI:** Blending rough editorial paper textures with clean neon-lit, hyper-rounded glass cards creates visual variety that keeps viewer attention high.
7. **Numeric Rollers Instead of Static Text:** All percentages, token counts, and price tags roll dynamically from zero or previous values to the target number.
8. **High-Contrast Typography Hierarchies:** Clear segregation between bold display grotesks, elegant editorial serifs, and mono-spaced technical code tags.
9. **Emissive Specular Reflections in 3D:** The metallic 3D meshes (chrome ribbons, robot chassis) use sharp anisotropic reflections, roughness roughness mapping, and bloom filters that reflect background elements.
10. **Micro-Camera Shakes on Impacts:** Score changes, VS drops, and fight impacts trigger a rapid 3-frame random displacement decay (`x: ±4px, y: ±3px` over 0.2s), providing physical weight to digital animations.
