const STAGES = [
  {
    key: "produksi",
    name: "Produksi",
    color: "#3f5b3a",
    subtitle: "Petani memanen padi dari sawah",
    steps: [
      "Padi dipanen saat bulir menguning",
      "Gabah dikumpulkan dan diikat",
      "Diangkut ke penggilingan",
    ],
    metricLabel: "PRODUKSI PADI",
    metricValue: "XX.XXX ton",
    metricUnit: "per kecamatan",
    bars: [0.35, 0.5, 0.45, 0.8, 0.65],
    hotspots: [
      {
        label: "Sawah",
        rect: [0, 60, 100, 40],
        step: 0,
        text: "Hamparan padi yang siap dipanen. Setiap batang dibentuk secara prosedural dari parameter baris dan jumlah tanaman.",
      },
      {
        label: "Petani",
        rect: [40, 50, 13, 40],
        step: 0,
        text: "Petani memanen padi dengan sabit saat bulir sudah menguning.",
      },
      {
        label: "Ikatan padi",
        rect: [58, 80, 14, 16],
        step: 1,
        text: "Padi yang sudah dipotong dikumpulkan dan diikat sebelum dibawa ke penggilingan.",
      },
      {
        label: "Ikatan padi",
        rect: [70, 77, 11, 14],
        step: 1,
        text: "Padi yang sudah dipotong dikumpulkan dan diikat sebelum dibawa ke penggilingan.",
      },
    ],
  },
  {
    key: "milling",
    name: "Milling",
    color: "#a87b51",
    subtitle: "Gabah digiling menjadi beras",
    steps: [
      "Gabah masuk lewat corong",
      "Kulit gabah dikupas",
      "Beras keluar dan dikarungkan",
    ],
    metricLabel: "RENDEMEN GILING",
    metricValue: "XX %",
    metricUnit: "gabah menjadi beras",
    bars: [0.3, 0.4, 0.5, 0.65, 0.6],
    hotspots: [],
  },
  {
    key: "packaging",
    name: "Packaging",
    color: "#d9a341",
    subtitle: "Beras dikemas untuk dijual",
    steps: [
      "Beras ditimbang dan dimasukkan",
      "Karung disegel",
      "Dikemas ukuran retail",
    ],
    metricLabel: "KAPASITAS KEMAS",
    metricValue: "XX.XXX kg",
    metricUnit: "per hari",
    bars: [0.3, 0.45, 0.4, 0.7, 0.85],
    hotspots: [],
  },
  {
    key: "distribusi",
    name: "Distribusi",
    color: "#c65d3b",
    subtitle: "Truk mengantar beras ke toko",
    steps: [
      "Dimuat dari gudang",
      "Mengikuti jalur distribusi",
      "Tiba di toko / pasar",
    ],
    metricLabel: "HARGA BERAS",
    metricValue: "Rp XX.XXX",
    metricUnit: "per kg",
    bars: [0.4, 0.5, 0.45, 0.7, 0.9],
    hotspots: [],
  },
];

const ICONS = [
  '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2c4.5 2.2 6.5 6.7 5.4 11-1 3.2-3.2 5.5-5.4 9-2.2-3.5-4.4-5.8-5.4-9C5.5 8.7 7.5 4.2 12 2z"/></svg>',
  '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.5 2h3l.5 2.4 1.7.7 2-1.4 2.1 2.1-1.4 2 .7 1.7 2.4.5v3l-2.4.5-.7 1.7 1.4 2-2.1 2.1-2-1.4-1.7.7-.5 2.4h-3l-.5-2.4-1.7-.7-2 1.4-2.1-2.1 1.4-2-.7-1.7L2 13.5v-3l2.4-.5.7-1.7-1.4-2 2.1-2.1 2 1.4 1.7-.7zM12 9a3 3 0 100 6 3 3 0 000-6z"/></svg>',
  '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7zm0 2.3L6 7.8l6 3.5 6-3.5zM5.3 9.5v6.8l5.7 3.3v-6.8zm13.4 0L13 12.8v6.8l5.7-3.3z"/></svg>',
  '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 6h11v9H2zm12 3h4l3 3v3h-7zM6 15.5a2 2 0 100 4 2 2 0 000-4zm11 0a2 2 0 100 4 2 2 0 000-4z"/></svg>',
];

const $ = (id) => document.getElementById(id);

const el = {
  tag: $("stageTag"),
  title: $("stageTitle"),
  subtitle: $("stageSubtitle"),
  steps: $("stageSteps"),
  metricLabel: $("metricLabel"),
  metricValue: $("metricValue"),
  metricUnit: $("metricUnit"),
  bars: $("bars"),
  stepper: $("stepper"),
  img: $("sceneImg"),
  empty: $("sceneEmpty"),
  hotspots: $("hotspots"),
  objectInfo: $("objectInfo"),
  play: $("playBtn"),
  playLabel: $("playLabel"),
  progress: $("progressBar"),
};

let current = 0;
let timer = null;

function buildStepper() {
  el.stepper.innerHTML = "";

  STAGES.forEach((s, i) => {
    if (i > 0) {
      const link = document.createElement("span");
      link.className = "link";
      link.dataset.index = i - 1;
      el.stepper.appendChild(link);
    }

    const b = document.createElement("button");
    b.type = "button";
    b.className = "step-btn";
    b.style.setProperty("--c", s.color);
    b.dataset.index = i;
    b.setAttribute("aria-label", `Tahap ${i + 1}: ${s.name}`);

    b.innerHTML =
      `<span class="step-circle">${ICONS[i]}<span class="badge">${i + 1}</span></span>` +
      `<span>${s.name}</span>`;

    b.addEventListener("click", () => setStage(i));
    el.stepper.appendChild(b);
  });
}

function updateStepper() {
  el.stepper.querySelectorAll(".step-btn").forEach((b) => {
    const on = Number(b.dataset.index) === current;

    b.classList.toggle("active", on);

    if (on) {
      b.setAttribute("aria-current", "step");
    } else {
      b.removeAttribute("aria-current");
    }
  });

  el.stepper.querySelectorAll(".link").forEach((l) => {
    l.classList.toggle("done", Number(l.dataset.index) < current);
  });
}

function renderPanel(s) {
  document.documentElement.style.setProperty("--stage", s.color);

  el.tag.textContent = `TAHAP ${current + 1} / ${STAGES.length}`;
  el.title.textContent = s.name;
  el.subtitle.textContent = s.subtitle;

  el.steps.innerHTML = s.steps
    .map((t, i) => `<li data-step="${i}"><span class="n">${i + 1}</span>${t}</li>`)
    .join("");

  el.metricLabel.textContent = s.metricLabel;
  el.metricValue.textContent = s.metricValue;
  el.metricUnit.textContent = s.metricUnit;

  el.bars.innerHTML = s.bars.map(() => "<span></span>").join("");

  requestAnimationFrame(() => {
    el.bars.querySelectorAll("span").forEach((bar, i) => {
      bar.style.height = `${8 + s.bars[i] * 44}px`;
      bar.style.opacity = 0.35 + 0.13 * i;
    });
  });
}

function highlightStep(i) {
  el.steps.querySelectorAll("li").forEach((li) => {
    li.classList.toggle("on", Number(li.dataset.step) === i);
  });
}

function renderScene(s) {
  el.empty.hidden = true;
  el.img.hidden = false;

  el.img.onerror = () => {
    el.img.hidden = true;
    el.empty.hidden = false;
    el.empty.textContent = s.hotspots.length
      ? "Gambar belum ada. Jalankan agriflow_part1.py untuk membuat assets/scene_produksi.svg."
      : "";
  };

  el.img.alt = `Ilustrasi tahap ${s.name}`;
  el.img.src = `assets/scene_${s.key}.png`;

  el.hotspots.innerHTML = "";

  s.hotspots.forEach((h) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "hotspot";
    b.setAttribute("aria-label", h.label);
    b.title = h.label;

    const [l, t, w, hh] = h.rect;

    Object.assign(b.style, {
      left: `${l}%`,
      top: `${t}%`,
      width: `${w}%`,
      height: `${hh}%`,
    });

    b.addEventListener("click", () => selectObject(b, h));
    el.hotspots.appendChild(b);
  });
}

function selectObject(btn, h) {
  stopAnimation();

  el.hotspots.querySelectorAll(".hotspot").forEach((x) => {
    x.classList.remove("selected");
  });

  btn.classList.add("selected");
  el.objectInfo.innerHTML = `<strong>${h.label}.</strong> ${h.text}`;

  highlightStep(h.step);
}

function stopAnimation() {
  clearTimeout(timer);
  timer = null;

  el.play.classList.remove("playing");
  document.getElementById("sceneWrap").classList.remove("is-playing");
  el.playLabel.textContent = "Putar animasi";
  el.progress.style.transition = "none";
  el.progress.style.width = "0";
}

function startAnimation() {
  const s = STAGES[current];
  let i = 0;

  el.play.classList.add("playing");
  document.getElementById("sceneWrap").classList.add("is-playing");
  el.playLabel.textContent = "Hentikan";

  const tick = () => {
    if (i >= s.steps.length) {
      stopAnimation();
      highlightStep(-1);
      return;
    }

    highlightStep(i);

    el.progress.style.transition = "none";
    el.progress.style.width = `${(i / s.steps.length) * 100}%`;

    void el.progress.offsetWidth;

    el.progress.style.transition = "width 1.4s linear";
    el.progress.style.width = `${((i + 1) / s.steps.length) * 100}%`;

    i += 1;
    timer = setTimeout(tick, 1400);
  };

  tick();
}

el.play.addEventListener("click", () => {
  if (timer) {
    stopAnimation();
    highlightStep(-1);
  } else {
    startAnimation();
  }
});

function setStage(i) {
  stopAnimation();

  current = (i + STAGES.length) % STAGES.length;

  const s = STAGES[current];

  renderPanel(s);
  renderScene(s);
  updateStepper();
  highlightStep(-1);

  el.objectInfo.textContent = s.hotspots.length
    ? "Klik petani, sawah, atau ikatan padi untuk melihat penjelasannya."
    : "Interaksi objek untuk tahap ini akan ditambahkan pada bagian berikutnya.";
}

document.addEventListener("keydown", (e) => {
  if (e.key === "ArrowRight") {
    setStage(current + 1);
  }

  if (e.key === "ArrowLeft") {
    setStage(current - 1);
  }
});

buildStepper();
setStage(0);