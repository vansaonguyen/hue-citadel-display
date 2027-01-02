// The nested outlines under the weights: five still lines, Light to Bold, and a gold one that follows the chosen weight.
// LETTERS is written by tools/update_website.py: the commands of each outline, then width and coordinates in Light and in Bold.
(() => {
  const LETTERS = [{"c":"MLLLLLLLLLLLLLLLLLLLZ","light":[428,46,0,60,46,60,654,46,700,145,700,132,654,132,383,296,383,296,654,282,700,382,700,368,654,368,46,382,0,282,0,296,46,296,317,132,317,132,46,145,0],"bold":[461,40,0,55,46,55,655,40,700,206,700,191,655,191,425,271,425,271,655,255,700,421,700,405,655,405,46,421,0,255,0,271,46,271,275,191,275,191,46,206,0]},{"c":"MLLLLLLLLLLLLLLLLLLLLLLLLLZ","light":[522,46,0,60,46,60,654,46,700,130,700,130,654,256,150,265,150,392,654,392,700,476,700,463,654,463,46,476,0,377,0,392,46,392,326,390,326,319,46,319,0,203,0,203,46,132,326,130,326,130,46,145,0],"bold":[602,40,0,55,44,55,653,40,700,248,700,247,653,285,416,318,416,354,653,353,700,562,700,546,653,546,44,562,0,415,0,423,44,423,311,390,311,357,44,359,0,243,0,245,44,212,311,179,311,179,44,186,0]},{"c":"MLLLLQQQQLQQLLLLLLLLLZMLQQLQQLZ","light":[409,46,0,60,46,60,654,46,700,288,700,297,700,303,694,309,688,309,680,332,680,349,663,366,646,366,622,366,307,366,283,349,266,332,250,309,250,309,232,373,46,389,0,298,0,296,46,231,254,132,254,132,46,146,0,132,321,267,321,278,321,286,330,294,338,294,349,294,604,294,616,286,624,278,633,267,633,132,633],"bold":[454,40,0,55,46,55,654,40,700,326,700,333,700,338,695,343,690,343,683,369,683,387,665,405,647,405,621,405,306,405,281,387,262,369,244,343,244,343,229,405,46,434,0,271,0,267,46,228,193,190,193,190,46,202,0,190,322,234,322,249,322,260,330,270,337,270,347,270,545,270,556,260,563,249,570,234,570,190,570]},{"c":"MLLLLQQLQQLLLQLLQQLQQLQQLQQLQQQQLQQQQZMLQQLQQLQLQLLQQLQQLLQQZ","light":[420,59,654,45,700,144,700,131,654,131,93,131,81,139,72,147,64,158,64,268,64,279,64,287,72,295,81,295,93,295,654,281,700,332,700,337,700,337,705,337,723,307,723,300,723,295,728,290,733,290,740,290,769,290,776,295,781,300,786,307,786,383,786,391,786,396,781,400,776,400,769,400,695,400,673,391,656,382,640,367,633,367,85,367,57,348,38,328,18,300,18,300,9,294,3,288,-3,279,-3,147,-3,138,-3,132,3,126,9,126,18,98,18,78,38,59,57,59,85,221,821,249,821,257,821,262,816,268,810,268,802,268,763,268,756,262,750,257,744,249,744,218,744,214,744,213,745,145,773,139,777,139,767,135,744,107,744,100,744,94,750,88,756,88,763,88,802,88,810,94,816,100,821,107,821,143,821,212,791,214,790,215,792,216,795,217,798],"bold":[465,54,655,39,700,205,700,190,655,190,156,190,145,202,137,213,129,229,129,229,129,246,129,258,137,270,145,270,156,270,655,254,700,374,700,379,700,379,705,379,725,362,725,352,725,344,732,337,740,337,750,337,796,337,807,344,814,352,821,362,821,420,821,431,821,438,814,445,807,445,796,445,702,445,681,434,664,422,648,404,640,404,60,404,44,393,32,382,21,366,21,366,11,359,5,352,-2,342,-2,116,-2,106,-2,100,5,93,11,93,21,77,21,65,32,54,43,54,58,258,831,290,831,300,831,306,824,313,818,313,808,313,772,313,762,306,756,300,749,290,749,255,749,251,749,250,750,171,776,164,778,164,770,160,749,128,749,118,749,112,756,105,762,105,772,105,808,105,818,112,824,118,831,128,831,168,831,247,805,249,804,252,806,254,808,254,811]}];
  const box = document.getElementById("nest");
  const slider = document.getElementById("wght");
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  const size = { M: 2, L: 2, Q: 4, Z: 0 };
  const names = { 300: "Light", 400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold" };

  // the outline at any weight, centred on x = 0
  const path = (letter, weight) => {
    const t = (weight - 300) / 400;
    const at = letter.light.map((v, i) => v + (letter.bold[i] - v) * t);
    let i = 1;
    let d = "";
    for (const command of letter.c) {
      d += command;
      for (let end = i + size[command]; i < end; i += 2) d += `${(at[i] - at[0] / 2).toFixed(1)} ${(-at[i + 1]).toFixed(1)} `;
    }
    return d;
  };

  const svg = letter => `<svg viewBox="-310 -950 620 970" aria-hidden="true">${[300, 400, 500, 600, 700].map(w => `<path d="${path(letter, w)}"/>`).join("")}<path class="live"/></svg>`;
  box.querySelector(".nest-l").innerHTML = LETTERS.map(svg).join("");
  const live = [...box.querySelectorAll(".live")];
  const label = box.querySelector("p");

  let now = 300;
  let frame = 0;
  const show = weight => {
    now = weight;
    live.forEach((p, i) => p.setAttribute("d", path(LETTERS[i], weight)));
    const w = Math.round(weight);
    const text = `${names[w] ? names[w] + " " : ""}${w}`;
    if (label.textContent !== text) label.textContent = text;
  };
  // moves through the given weights, each with its own time
  const play = steps => {
    cancelAnimationFrame(frame);
    if (still.matches) return show(steps.at(-1)[0]);
    let from = now;
    let start = null;
    const tick = time => {
      start ??= time;
      const [to, ms] = steps[0];
      const t = Math.min(1, (time - start) / ms);
      show(from + (to - from) * (1 - Math.cos(Math.PI * t)) / 2);
      if (t === 1) {
        steps = steps.slice(1);
        from = to;
        start = time;
      }
      if (steps.length) frame = requestAnimationFrame(tick);
    };
    frame = requestAnimationFrame(tick);
  };

  const follow = () => { if (+slider.value !== now) play([[+slider.value, 350]]); };
  slider.addEventListener("input", () => { cancelAnimationFrame(frame); show(+slider.value); });
  document.addEventListener("click", e => { if (e.target.closest("[data-w]")) follow(); });

  show(+slider.value);
  let seen = false;
  new IntersectionObserver(([entry]) => {
    if (entry.intersectionRatio >= 0.5 && !seen) {
      seen = true;
      if (still.matches) return;
      show(300);
      play([[700, 2800], [+slider.value, 900]]);
    } else if (!entry.isIntersecting) seen = false;
  }, { threshold: [0, 0.5] }).observe(box);
})();
