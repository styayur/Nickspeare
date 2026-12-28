async ({icon, popup, fixture, label, title, body, note}) => {
  const canvas = document.createElement("canvas");
  canvas.width = 1280;
  canvas.height = 800;
  const ctx = canvas.getContext("2d", {alpha: false});
  ctx.imageSmoothingQuality = "high";

  async function image(data) {
    const img = new Image();
    img.src = data;
    await img.decode();
    return img;
  }
  function box(x, y, width, height, radius) {
    ctx.beginPath();
    ctx.roundRect(x, y, width, height, radius);
  }
  function roundedImage(img, x, y, width, height, radius) {
    ctx.save();
    box(x, y, width, height, radius);
    ctx.clip();
    ctx.drawImage(img, x, y, width, height);
    ctx.restore();
  }
  function text(value, x, y, font, color, lineHeight = 0) {
    ctx.fillStyle = color;
    ctx.font = font;
    ctx.textBaseline = "top";
    for (const line of value.split("\n")) {
      if (x + ctx.measureText(line).width > 750) throw Error("Store copy overlaps popup");
      ctx.fillText(line, x, y);
      y += lineHeight;
    }
  }

  const rule = "#cfc2aa";
  if (fixture) {
    ctx.drawImage(await image(fixture), 0, 0, 1280, 800);
    ctx.fillStyle = "rgba(243,236,220,0.42)";
    ctx.fillRect(0, 0, 1280, 800);
    ctx.fillStyle = "rgba(251,246,234,0.886)";
    ctx.fillRect(0, 0, 700, 800);
  } else {
    // Reproducible two-level paper grain.
    const paper = ctx.createImageData(1280, 800);
    let seed = 1415;
    for (let i = 0; i < paper.data.length; i += 4) {
      seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
      const v = seed >>> 31;
      paper.data[i] = 243 - v;
      paper.data[i + 1] = 236 - v;
      paper.data[i + 2] = 220 - v;
      paper.data[i + 3] = 255;
    }
    ctx.putImageData(paper, 0, 0);
    box(28, 28, 1224, 744, 17);
    ctx.strokeStyle = "#dacbb1";
    ctx.stroke();
  }
  box(18, 18, 1244, 764, 22);
  ctx.strokeStyle = rule;
  ctx.lineWidth = 2;
  ctx.stroke();
  roundedImage(await image(icon), 62, 52, 62, 62, 13);
  text("NICKSPEARE", 144, 58, "bold 26px Georgia, serif", "#0f172a");
  text(label.toUpperCase(), 144, 91, "12px Consolas, monospace", "#7d2d2a");
  ctx.fillStyle = rule;
  ctx.fillRect(62, 132, 540, 1);
  ctx.fillRect(64, 636, 538, 1);
  text(title, 62, 174, "bold 54px Georgia, serif", "#1e1b16", 63);
  text(body, 64, 342, "22px Georgia, serif", "#665f54", 36);
  text(note, 64, 662, "14px Consolas, monospace", "#7d2d2a", 20);

  ctx.save();
  ctx.shadowColor = "rgba(43,31,18,0.47)";
  ctx.shadowBlur = 40;
  ctx.shadowOffsetX = 12;
  ctx.shadowOffsetY = 18;
  box(760, 44, 474, 718, 24);
  ctx.fillStyle = "#f3ecdc";
  ctx.fill();
  ctx.restore();
  roundedImage(await image(popup), 760, 44, 474, 718, 14);
  box(760, 44, 474, 718, 14);
  ctx.strokeStyle = "#cdbca0";
  ctx.lineWidth = 1;
  ctx.stroke();
  return canvas.toDataURL("image/png").split(",")[1];
}
