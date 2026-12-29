// Keep the original timelines, gestures and measurement data shared across languages.
window.localizeEnglish = (cases, measured) => {
  document.documentElement.lang = 'en';
  document.title = 'Motion Lab · Compare SwiftUI and Web motion';
  const labels = {
    '[data-mode=pair]': 'Side by side',
    '[data-mode=split]': 'Slider',
    '[data-mode=solo]': 'Web only',
    '[data-mode=live]': 'Try both',
    '.section h1': 'Examples',
    '.guide h2': 'How to try it',
    '#more': 'Details',
    '#originalLabel': 'Original',
    '#rightPanel figcaption': 'Web',
    '.interact': 'Interactive',
    '.split-label span:first-child': 'Original',
    '.split-label span:last-child': 'Web',
    '#online strong': 'Try each side independently',
    '#online p': 'Stringers runs on the left and the Web version on the right. If the demo fails to load, return to the recording.',
    '#backToVideo': 'Recording',
    '#manual span': 'Manual control',
    '#sync': 'Back to sync'
  };
  // Translate the text node only, leaving icons, badges and event targets intact.
  for (const [selector, text] of Object.entries(labels)) {
    const element = document.querySelector(selector);
    const node = Array.from(element.childNodes).find(n => n.nodeType === Node.TEXT_NODE && n.textContent.trim());
    if (node) node.textContent = text;
  }
  const controls = {
    '.modes': ['Comparison mode'],
    '[data-mode=live]': ['Try both', 'Load the live Stringers demo and try each version independently'],
    '#keyboard': ['Keyboard shortcuts', 'Keyboard shortcuts (?)'],
    '#full': ['Full screen', 'Full screen (F)'],
    'nav': ['Choose an example'],
    '#web': ['Interactive Web version. Press Enter to try it.'],
    '#divider': ['Comparison slider'],
    '#restart': ['Replay', 'Replay (R)'],
    '#prevFrame': ['Previous frame', 'Previous frame (←)'],
    '#toggle': ['Play', 'Play / pause (Space)'],
    '#nextFrame': ['Next frame', 'Next frame (→)'],
    '#scrub': ['Synced timeline'],
    '#repeat': ['Loop', 'Loop (L)'],
    '#dismiss': ['Close']
  };
  for (const [selector, [name, title]] of Object.entries(controls)) {
    const control = document.querySelector(selector);
    control.setAttribute('aria-label', name);
    if (title) control.title = title;
  }

  const copy = {
    orb: {
      name: 'Particle Orb', en: '7,600 particles',
      tip: 'Drag to rotate the orb or hold the mic to simulate speech.',
      hint: 'The volume is simulated. Your microphone stays off.',
      points: ['Voice pulse', 'Sphere twists', 'Ring forms', 'Sphere returns'],
      intro: 'A pulse travels from the equator to the poles. The particles spiral into a tilted ring. Press or drag to interrupt the sequence.',
      props: ['Particles', 'Simulation step', 'Ring response / damping ratio'],
      diff: 'A fixed random seed changes the position of individual points. Trail brightness and system fonts also differ.',
      measured: 'Over 165 frames at 420 × 914, the vertical span of the central 95% of bright pixels differed by 2.9 px on average and 12 px at most. During expansion, the Web version crossed 220 px about 34 ms later.'
    },
    menu: {
      name: 'Radial Menu', en: '6 sectors',
      tip: 'Hold the center, slide to an icon and release to confirm.',
      hint: 'Slide back to the center and release to cancel. All actions are simulated.',
      points: ['Menu opens', 'Selection changes', 'Selection holds', 'Release to confirm', 'Menu closes'],
      intro: 'Six sectors spring open in sequence. The drag angle selects a sector. On release, the highlight holds briefly before the confirmation appears.',
      props: ['Initial delay', 'Delay between sectors', 'Selection hold'],
      diff: 'The vector icons were redrawn. Text, highlights and fine streaks of light vary. Without WebGL, the background is simpler.',
      measured: 'Across 165 frames, the average green channel of each full frame peaked at 2.80 s and fell below 29 at 3.37 s in both versions. This tracks the glow timing only. Check the icons visually.'
    },
    wave: {
      name: 'Liquid Fill', en: '112 samples',
      tip: 'Tap to add water, swipe sideways to make waves or drag down to drain.',
      hint: 'Watch how the number bends and changes color as the water rises.',
      points: ['Drop falls', 'Splash', 'Refraction', 'High water', 'Drain'],
      intro: 'A simulated water surface responds to drops and swipes. Bubbles and highlights move with the waves as the digits bend underwater.',
      props: ['Surface samples', 'Simulation step', 'Water per tap'],
      diff: 'Bubbles and splashes vary. The digit outlines and refraction are approximations. Lighting is simpler without WebGL.',
      measured: 'From 1.25 to 1.45 s, we sampled the lower edge of one falling drop every 50 ms at 420 × 914. The largest vertical difference across five samples was 2 px. Use slow playback to inspect the splash.'
    },
    grid: {
      name: 'Press Grid', en: '9 × 29 keys',
      tip: 'Hold a key, drag across the grid and release to see the ripple.',
      hint: 'Sweep across several rows and quickly reverse direction.',
      points: ['Swipe across keys', 'Center press', 'Rebound wave', 'Second press'],
      intro: 'Each key sinks vertically. Nearby keys follow with a delay based on distance. Releasing the key sends out a second wave.',
      props: ['Grid', 'Delay per cell', 'Minimum press'],
      diff: 'Contact shadows and warm reflections are approximations. Browser performance affects how smoothly the grid responds to repeated gestures.',
      measured: 'Across 166 samples, we tracked the average green channel at 25 points around one key. Its orange tint peaked at 4.33 s in both versions. Lighting and shadows on nearby keys still differ.'
    }
  };
  for (const item of cases) {
    const { points, props, measured: result, ...other } = copy[item.id];
    Object.assign(item, other);
    item.points = item.points.map(([time], i) => [time, points[i]]);
    item.props = item.props.map(([, value], i) => [props[i], value]);
    measured[item.id] = result;
  }
};
