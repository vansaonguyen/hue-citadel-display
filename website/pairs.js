(() => {
  const PAIRS = [
    { f: "Be Vietnam Pro", k: "Sans", s: "system-ui, sans-serif",
      vi: ["ĐÊM HOÀNG CUNG SÁNG ĐÈN", "Khi trời sẫm lại, Đại Nội thắp đèn lồng dọc các hành lang. Du khách đi chậm qua Điện Thái Hoà, nghe nhã nhạc vọng ra từ sân chầu và ngắm mái ngói lưu ly ánh lên dưới trăng."],
      en: ["THE IMPERIAL CITY AFTER DARK", "As the sky darkens, lanterns are lit along the corridors of the Imperial City. Visitors walk slowly past Thái Hoà Palace, hearing court music drift across the great courtyard while the glazed roof tiles catch the moonlight."] },
    { f: "Literata", k: "Serif", s: "Georgia, serif",
      vi: ["NHÃ NHẠC CUNG ĐÌNH", "Nhã nhạc là âm nhạc nghi lễ của triều Nguyễn, được UNESCO ghi danh năm 2003. Tiếng trống, tiếng sáo và đàn nguyệt hoà vào nhau theo những khuôn phép có từ hai thế kỷ trước, chậm rãi và trang nghiêm."],
      en: ["MUSIC OF THE NGUYỄN COURT", "Nhã nhạc, the ceremonial music of the Nguyễn court, was inscribed by UNESCO in 2003. Drums, flutes and the moon lute follow forms set down two centuries ago, unhurried and solemn."] },
    { f: "Bricolage Grotesque", k: "Sans", s: "system-ui, sans-serif",
      vi: ["ÁO DÀI TÍM BÊN SÔNG HƯƠNG", "Màu tím Huế không rực rỡ mà trầm, như hoàng hôn trên sông Hương. Những ngày lễ hội, hàng trăm tà áo dài tím nối nhau dọc bờ sông, từ cầu Trường Tiền về phía chùa Thiên Mụ."],
      en: ["PURPLE ÁO DÀI BY THE RIVER", "Huế purple is not bright but deep, like dusk over the Perfume River. On festival days hundreds of purple áo dài line the bank, from Trường Tiền Bridge towards Thiên Mụ Pagoda."] },
    { f: "Newsreader", k: "Serif", s: "Georgia, serif",
      vi: ["NGỌ MÔN MỞ MÙA LỄ HỘI", "Ngọ Môn là cổng chính phía nam của Hoàng thành, nơi xưa kia nhà vua ngự xem lễ. Lầu Ngũ Phụng phía trên có chín mái, lợp ngói hoàng lưu ly ở giữa và ngói thanh lưu ly hai bên."],
      en: ["NGỌ MÔN OPENS THE FESTIVAL", "Ngọ Môn is the main southern gate of the Imperial City, where the emperor once watched ceremonies. The Five Phoenix Pavilion above it has nine roofs, yellow glazed tiles in the centre and green ones on either side."] },
    { f: "Hanken Grotesk", k: "Sans", s: "system-ui, sans-serif",
      vi: ["THUYỀN RỒNG XUÔI DÒNG HƯƠNG", "Chiều xuống, thuyền rồng rời bến, chở khách xuôi sông nghe ca Huế. Người hát ngồi giữa khoang, tiếng đàn tranh lẫn vào tiếng mái chèo khua nhẹ trên mặt nước."],
      en: ["SONGS ON THE PERFUME RIVER", "At dusk the dragon boats leave the pier and carry guests downriver to hear ca Huế. The singers sit in the middle of the cabin, the zither mixing with the soft sound of oars on the water."] },
    { f: "Fraunces", k: "Serif", s: "Georgia, serif",
      vi: ["KINH THÀNH TRONG MƯA THU", "Mùa thu, mưa Huế dầm dề nhiều ngày liền. Rêu xanh phủ lên tường thành, hồ sen trong Hoàng thành lặng như mặt gương, và cả thành phố như chậm lại theo nhịp mưa rơi."],
      en: ["THE CITADEL IN AUTUMN RAIN", "In autumn the rain in Huế falls for days on end. Moss greens the citadel walls, the lotus ponds inside the Imperial City lie still as a mirror, and the whole city slows to the rhythm of the rain."] },
  ];
  const grid = document.getElementById("pairs-grid");
  if (!grid) return;
  const inH = document.getElementById("pair-h"), inP = document.getElementById("pair-p");
  const langSeg = document.getElementById("pair-lang"), reset = document.getElementById("pair-reset");
  let lang = "vi";
  try { lang = localStorage.getItem("hue-pairs-lang") === "en" ? "en" : "vi"; } catch (e) {}
  const ground = () => { const b = document.querySelector("#ground [aria-pressed=true]"); return b ? b.dataset.v : "wb"; };
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };

  function render() {
    const g = ground(), h = inH.value.trim(), p = inP.value.trim();
    grid.textContent = "";
    PAIRS.forEach((x, i) => {
      const card = el("article", "pair pane " + (g === "both" ? (i % 2 ? "wb" : "bw") : g));
      const meta = el("div", "pair-meta");
      meta.append(el("span", "", x.f), el("span", "", x.k));
      const hd = el("h3", "pair-h", h || x[lang][0]);
      const pp = el("p", "pair-p", p || x[lang][1]);
      pp.style.fontFamily = '"' + x.f + '", ' + x.s;
      pp.lang = (p ? document.documentElement.lang : lang);
      card.append(meta, hd, pp);
      grid.append(card);
    });
    langSeg.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.v === lang)));
    reset.disabled = !h && !p && lang === "vi";
  }
  inH.addEventListener("input", render);
  inP.addEventListener("input", render);
  langSeg.addEventListener("click", (e) => { const b = e.target.closest("button"); if (!b) return; lang = b.dataset.v; try { localStorage.setItem("hue-pairs-lang", lang); } catch (er) {} render(); });
  reset.addEventListener("click", () => { inH.value = ""; inP.value = ""; lang = "vi"; try { localStorage.removeItem("hue-pairs-lang"); } catch (er) {} render(); inH.focus(); });
  document.getElementById("ground").addEventListener("click", () => render());
  render();
})();
