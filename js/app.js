(function(){
  const C = window.COMPANY, BRANDS = window.BRANDS, P = window.PRODUCTS;
  const brandById = Object.fromEntries(BRANDS.map(b => [b.id, b]));
  const $ = s => document.querySelector(s);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  const PHOTO = /^(rpvc-|swr-pipes|cpvc-|casing|upvc-plumbing)/;
  const pageBrand = document.body.dataset.brand || null;

  function waLink(text){ return `https://wa.me/${C.whatsapp}?text=${encodeURIComponent(text)}`; }
  function waSubject(subject){ return waLink(`Hello Glonex Plast, I would like to enquire about: ${subject}. Please share price and availability.`); }
  function bindWa(root){
    (root||document).querySelectorAll("[data-wa]").forEach(a => { a.href = waSubject(a.dataset.wa); a.target = "_blank"; a.rel = "noopener"; });
  }

  /* ---------- hero reel (animated GIF-style) ---------- */
  const fr = $("#reelFrames");
  if(fr){
    const frames = [
      ["img/plant-1.jpg","Precision extrusion"], ["img/plant-2.jpg","Quality testing"],
      ["img/plant-3.jpg","Production at scale"], ["img/plant-4.jpg","Packed & dispatched"],
      ["img/hero-agri.jpg","Irrigating farms"], ["img/hero-aqua.jpg","Safe water at home"],
      ["img/hero-drain.jpg","Draining modern cities"], ["img/casing-pipes.jpg","Reaching groundwater"]
    ];
    const dots = $("#reelDots");
    frames.forEach(([src,t],i) => {
      const im = new Image(); im.src = src; im.alt = t; fr.appendChild(im);
      const li = document.createElement("li"); li.title = t; li.onclick = () => show(i); dots.appendChild(li);
    });
    let cur = 0, timer;
    function show(i){
      const imgs = fr.children;
      imgs[cur].classList.remove("on"); dots.children[cur].classList.remove("on");
      cur = (i + frames.length) % frames.length;
      void imgs[cur].offsetWidth; imgs[cur].classList.add("on"); dots.children[cur].classList.add("on");
      $("#reelStep").textContent = String(cur+1).padStart(2,"0");
      const tx = $("#reelText"); tx.textContent = frames[cur][1]; tx.style.animation="none"; void tx.offsetWidth; tx.style.animation="";
      const bar = $("#reelBar"); bar.classList.remove("run"); void bar.offsetWidth; bar.classList.add("run");
      clearTimeout(timer); timer = setTimeout(() => show(cur+1), 3600);
    }
    show(0);
  }

  /* ---------- product strip ---------- */
  if($("#strip")){
    const uniq = [...new Set(P.filter(p => !PHOTO.test(p.img)).map(p => p.img))];
    $("#strip").innerHTML = [...uniq, ...uniq].map(s => `<img src="img/${s}" alt="" loading="lazy">`).join("");
  }

  /* ---------- brand cards (link to brand pages) ---------- */
  const bg = $("#brandGrid");
  if(bg){
    const ex = bg.dataset.exclude;
    bg.innerHTML = BRANDS.filter(b => b.id !== ex).map(b => `
      <a class="bcard" style="--c:${b.color}" href="${b.page}">
        <img src="${b.hero}" alt="${esc(b.name)}" loading="lazy">
        <div class="bc-body"><h3>${esc(b.name)}</h3><p>${esc(b.segment)}</p>
        <div class="count">${P.filter(p=>p.b===b.id).length} products →</div></div>
      </a>`).join("");
  }

  /* ---------- brand page header/intro ---------- */
  if(pageBrand){
    const b = brandById[pageBrand];
    $("#bCert").textContent = b.cert;
    $("#bSlogan").textContent = b.slogan;
    $("#brandIntro").style.setProperty("--c", b.color);
    $("#brandIntro").innerHTML = `<div><p>${esc(b.intro)}</p>${b.intro2?`<p>${esc(b.intro2)}</p>`:""}
      ${b.line?`<div class="bb-line">${esc(b.line)}</div>`:""}</div>
      ${b.apps.length?`<div class="apps-box"><h4>Applications</h4><ul>${b.apps.map(a=>`<li>${esc(a)}</li>`).join("")}</ul></div>`:""}`;
  }

  /* ---------- product grid ---------- */
  const grid = $("#grid");
  const tabs = $("#tabs");
  const params = new URLSearchParams(location.search);
  let state = { brand: pageBrand || params.get("brand") || "all", group: "all", q: "" };
  if(!brandById[state.brand]) state.brand = "all";

  function card(p){
    const br = brandById[p.b], i = P.indexOf(p);
    return `<article class="card" style="--c:${br.color}">
      <button class="pic" data-i="${i}" aria-label="View ${esc(p.n)}"><img class="${PHOTO.test(p.img)?"photo":""}" src="img/${p.img}" alt="${esc(p.n)} - ${esc(br.name)}" loading="lazy"><span class="tag">${esc(br.name)}</span></button>
      <div class="body"><div class="grp">${esc(br.segment)} · ${esc(p.g)}</div><h4>${esc(p.n)}</h4>
      <div class="sz"><b>Sizes:</b> ${esc(p.s)}</div>
      <a class="btn btn-wa sm block" data-wa="${esc(p.n+" ("+br.name+")")}" href="#"><svg class="wa-ico"><use href="#wa"/></svg>Enquire on WhatsApp</a></div>
    </article>`;
  }
  function paint(list){
    grid.innerHTML = list.map(card).join("");
    bindWa(grid);
    grid.querySelectorAll(".pic").forEach(el => el.onclick = () => openModal(P[+el.dataset.i]));
    if($("#empty")) $("#empty").hidden = list.length > 0;
  }

  if(grid && grid.dataset.mode === "featured"){
    paint(P.filter(p => p.feat).slice(0, 8));
  } else if(grid){
    if(tabs){
      tabs.innerHTML = `<button class="tab" data-b="all">All products</button>` +
        BRANDS.map(b => `<button class="tab" style="--c:${b.color}" data-b="${b.id}">${esc(b.name)}</button>`).join("");
      tabs.onclick = e => { const t = e.target.closest(".tab"); if(!t) return; state.brand = t.dataset.b; state.group = "all";
        history.replaceState(null, "", state.brand === "all" ? location.pathname : `?brand=${state.brand}`); render(); };
    }
    const search = $("#search");
    if(search) search.oninput = e => { state.q = e.target.value.trim().toLowerCase(); render(); };

    function render(){
      if(tabs) tabs.querySelectorAll(".tab").forEach(t => t.classList.toggle("on", t.dataset.b === state.brand));
      const inBrand = P.filter(p => state.brand === "all" || p.b === state.brand);
      const groups = [...new Set(inBrand.map(p => p.g))];
      const chips = $("#chips");
      chips.innerHTML = groups.length > 1 ? [`<button class="chip" data-g="all">All</button>`, ...groups.map(g => `<button class="chip" data-g="${esc(g)}">${esc(g)}</button>`)].join("") : "";
      chips.querySelectorAll(".chip").forEach(c => { c.classList.toggle("on", c.dataset.g === state.group); c.onclick = () => { state.group = c.dataset.g; render(); }; });
      let list = inBrand.filter(p => state.group === "all" || p.g === state.group);
      if(state.q) list = list.filter(p => (p.n+" "+p.g+" "+p.d+" "+brandById[p.b].name+" "+brandById[p.b].segment).toLowerCase().includes(state.q));
      paint(list);
    }
    render();
  }

  /* ---------- modal ---------- */
  const modal = $("#modal");
  function openModal(p){
    const br = brandById[p.b];
    modal.style.setProperty("--c", br.color);
    $("#mImg").src = "img/" + p.img; $("#mImg").alt = p.n;
    $("#mTag").textContent = br.name; $("#mTitle").textContent = p.n; $("#mDesc").textContent = p.d;
    const rows = [["Range", br.segment], ["Category", p.g], ["Sizes", p.s], ["Standard", br.cert]];
    (p.x||[]).forEach(x => rows.push(["Details", x]));
    $("#mSpec").innerHTML = rows.map(([k,v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join("");
    $("#mWa").dataset.wa = `${p.n} (${br.name})`; bindWa(modal);
    modal.showModal();
  }
  if(modal){
    $("#mClose").onclick = () => modal.close();
    modal.addEventListener("click", e => { if(e.target === modal) modal.close(); });
  }

  /* ---------- contact form -> WhatsApp ---------- */
  const form = $("#enqForm");
  if(form){
    form.onsubmit = e => {
      e.preventDefault();
      const f = new FormData(form);
      const lines = ["Hello Glonex Plast, I have an enquiry.",
        `Name: ${f.get("name")}`, f.get("city") ? `City: ${f.get("city")}` : "",
        `Range: ${f.get("range")}`, `I am a: ${f.get("who")}`, f.get("msg") ? `Requirement: ${f.get("msg")}` : ""].filter(Boolean);
      window.open(waLink(lines.join("\n")), "_blank", "noopener");
    };
  }

  /* ---------- nav ---------- */
  const burger = $("#burger"), links = $("#links");
  burger.onclick = () => links.classList.toggle("open");
  document.querySelectorAll(".yr").forEach(el => el.textContent = new Date().getFullYear());
  bindWa(document);
})();
