const byId = id => document.getElementById(id);
const canvas = byId('art');
const ctx = canvas.getContext('2d');
const paper = '#f4e8ca', ink = '#50392c', red = '#ac5040', cream = '#fff4db';
const mix = (hex, delta) => '#' + hex.slice(1).match(/../g)
  .map(c => Math.max(0, Math.min(255, parseInt(c, 16) + delta)).toString(16).padStart(2, '0')).join('');
function rng(i) {
  let n = Math.imul(i ^ 8137, 0x45d9f3b);
  n = Math.imul(n ^ (n >>> 16), 0x45d9f3b);
  return ((n ^ (n >>> 16)) >>> 0) / 4294967296;
}

function rect(x, y, w, h, fill, r = 0) {
  ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.fillStyle = fill; ctx.fill();
}
function oval(x, y, rx, ry, fill, tilt = 0) {
  ctx.beginPath(); ctx.ellipse(x, y, rx, ry, tilt, 0, 2 * Math.PI); ctx.fillStyle = fill; ctx.fill();
}
function line(points, fill, width = 2) {
  ctx.beginPath(); points.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y));
  ctx.strokeStyle = fill; ctx.lineWidth = width; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke();
}
function polygon(points, fill) {
  ctx.beginPath(); points.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y));
  ctx.closePath(); ctx.fillStyle = fill; ctx.fill();
}
function glaze(x, y, h, color, strength = 28) {
  const g = ctx.createLinearGradient(x, y, x, y + h);
  g.addColorStop(0, mix(color, strength)); g.addColorStop(.4, color); g.addColorStop(1, mix(color, -strength)); return g;
}
function clay(x, y, rx, ry, color, tilt = 0) {
  oval(x + 3, y + Math.min(7, ry / 2), rx, ry, '#50302029', tilt);
  oval(x, y, rx, ry, glaze(x, y - ry, ry * 2, color), tilt);
}
function block(x, y, w, h, color, r = 8) {
  rect(x + 3, y + 5, w, h, '#39271935', r);
  rect(x, y, w, h, glaze(x, y, h, color), r);
}
function label(s, x, y, size = 20, color = ink, align = 'center') {
  ctx.font = `${size}px Storyboard, "Noto Sans CJK KR", sans-serif`;
  ctx.textBaseline = 'alphabetic'; ctx.textAlign = align; ctx.fillStyle = color; ctx.fillText(s, x, y);
}
function place(x, y, s, fn) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, Math.abs(s)); fn(); ctx.restore();
}
function arrow(x, y, x2, y2) {
  const a = Math.atan2(y2 - y, x2 - x);
  line([[x, y], [x2, y2]], red, 3);
  polygon([[x2, y2], [x2 - 13 * Math.cos(a - .45), y2 - 13 * Math.sin(a - .45)],
    [x2 - 13 * Math.cos(a + .45), y2 - 13 * Math.sin(a + .45)]], red);
}
function texture() {
  for (let i = 0; i < 12500; i++) {
    const x = rng(i * 4) * 540, y = rng(i * 4 + 1) * 540, s = .25 + rng(i * 4 + 2) * 1.35;
    ctx.fillStyle = i % 2 ? '#fff0c018' : '#49331c14'; ctx.fillRect(x, y, s, s);
  }
}

function cutlet(x, y, mode = 'gold', scale = 1, bite = false) {
  place(x, y, scale, () => {
    const raw = mode === 'raw', gold = mode === 'gold';
    const color = raw ? '#c68180' : gold ? '#b46b30' : '#d9ad74';
    const path = new Path2D(bite
      ? 'M-92 -25 Q-74 -52 -26 -53 Q23 -61 52 -38 Q43 -30 49 -20 Q55 -14 63 -14 Q55 -4 66 5 Q74 12 89 7 Q84 35 49 49 Q4 65 -53 48 Q-109 36 -102 -5Z'
      : 'M-92 -25 Q-74 -52 -26 -53 Q27 -64 71 -34 Q115 -5 91 28 Q66 62 9 58 Q-31 67 -76 42 Q-112 25 -102 -5Z');
    ctx.save(); ctx.translate(1, 8); ctx.fillStyle = '#6b492c54'; ctx.fill(path); ctx.restore();
    ctx.fillStyle = glaze(0, -56, 118, color, 36); ctx.fill(path);
    ctx.save(); ctx.clip(path);
    if (raw) {
      line([[-104, 13], [-77, 32], [-44, 46], [-15, 52], [24, 49], [60, 38], [94, 17]], '#efc0a8', 13);
      for (let i = 0; i < 9; i++) {
        const sx = -83 + i * 18, sy = rng(i + 15) * 48 - 32;
        line([[sx, sy], [sx + 10, sy + 2], [sx + 15, sy + 6]], '#e7a39b', 2);
      }
    } else {
      for (let i = 0; i < 290; i++) {
        const x = rng(i * 7) * 215 - 108, y = rng(i * 7 + 2) * 122 - 60;
        oval(x, y, 1 + 3 * rng(i * 7 + 3), 1.6, mix(color, i % 3 === 0 ? -32 : 37), rng(i * 7 + 4) * 3);
      }
    }
    if (mode === 'flour') oval(-6, -5, 103, 60, '#fff9e4c0');
    if (mode === 'egg') oval(-6, -5, 103, 60, '#efac3dad');
    ctx.restore();
    if (bite) line([[54, -33], [51, -24], [59, -16], [69, -17], [64, -5], [71, 3], [83, 4]], '#efd0a0', 7);
  });
}
function sauce(x, y, s = 1) {
  place(x, y, s, () => {
    const p = new Path2D('M-62 -24 Q-47 -44 -19 -36 Q15 -44 37 -26 Q75 -18 64 5 Q47 14 45 28 Q16 46 -22 31 Q-57 41 -70 17 Q-81 -3 -62 -24Z');
    ctx.fillStyle = glaze(0, -40, 80, '#824429', 22); ctx.fill(p);
    line([[-53, -20], [-35, -27], [-13, -25], [7, -29], [24, -25]], '#b9774b', 3);
  });
}
function mound(x, y, type, scale = 1) {
  place(x, y, scale, () => {
    const greens = type === 'cabbage', color = greens ? '#a3b665' : '#eee0bb';
    clay(0, 0, 44, 28, color);
    for (let i = 0; i < 100; i++) {
      const a = rng(i * 4) * 6.283, r = Math.sqrt(rng(i * 4 + 1));
      const x = Math.cos(a) * r * 40, y = Math.sin(a) * r * 25;
      const hue = mix(color, 32 - Math.floor(rng(i * 4 + 3) * 52));
      if (greens) line([[x - 4, y + 1], [x, y - 2], [x + 7, y - 3]], hue, 2);
      else oval(x, y, 4.1, 1.8, hue, (rng(i * 4 + 2) - .5) * 2.7);
    }
  });
}
function plate(bite = false, plating = false) {
  clay(273, 397, 211, 102, '#ae8e66', -.04);
  clay(269, 381, 216, 105, '#dfdccb', -.04);
  clay(269, 370, 216, 103, '#fff9e8', -.04);
  oval(272, 370, 186, 81, '#e7dec7', -.04);
  oval(272, 375, 181, 76, '#fff7e3', -.04);
  cutlet(216, 375, 'gold', 1.15, bite);
  sauce(209, 362, bite ? .75 : .97);
  mound(367, 332, 'cabbage', 1.12);
  mound(382, 405, 'rice', .93);
  if (bite) {
    for (let i = 0; i < 9; i++) clay(324 + rng(i * 3) * 26, 374 + rng(i + 9) * 19, 2.6, 1.2, '#b57c43');
  }
  if (plating) {
    line([[211, 348], [212, 329], [222, 302], [226, 272]], '#85492e', 7);
    place(259, 268, .8, () => { clay(-12, 0, 43, 14, '#9b6544', -.25); line([[22,-8],[106,-36]], '#a88f71', 10); });
  }
}
function bowl(x, y, color, fill, size = 1) {
  place(x, y, size, () => {
    clay(0, 8, 53, 24, color);
    clay(0, 0, 56, 22, mix(color, 16));
    oval(0, -2, 47, 16, fill);
  });
}
function diagram() {
  for (const [word, x, y, ax] of [
    ['소스', 164, 163, 207], ['빵가루', 164, 225, 207], ['달걀물', 354, 285, 326],
    ['밀가루', 164, 340, 207], ['돼지 등심', 356, 407, 324],
    ['양배추', 122, 465, 149], ['밥', 447, 465, 417],
  ]) {
    label(word, x, y + 6, 19, ink, x < 250 ? 'right' : 'left');
    line([[x + (x < 250 ? 8 : -8), y], [ax, y]], '#a7886b', 1);
  }
  bowl(272, 161, '#cfb695', '#87462b', .78);
  bowl(272, 226, '#bd8558', '#dbad70', .95);
  bowl(272, 284, '#e6d5b4', '#e7a132', .9);
  bowl(272, 340, '#c8b794', '#fff2d5', .9);
  cutlet(268, 402, 'raw', .48);
  clay(272, 490, 103, 23, '#fdf5df');
  mound(172, 467, 'cabbage', .52); mound(392, 468, 'rice', .48);
}

function pig(x, y, s, seated = false, adult = false) {
  place(x, y, s, () => {
    const color = adult ? '#c68b82' : '#e4a69c';
    oval(-3, 7, 64, 10, '#68453355');
    line([[-53,-32],[-65,-41],[-72,-36],[-69,-29]], color, 5);
    for (const dx of [-39, -23, 16, 34]) {
      block(dx, seated ? -9 : -23, 13, seated ? 13 : 26, mix(color, -17), 5);
      rect(dx, seated ? 0 : -1, 12, 5, '#785b4d', 2);
    }
    clay(-12, seated ? -20 : -38, 52, 29, color);
    clay(37, seated ? -22 : -42, 30, 25, mix(color, 5));
    polygon([[18, -56], [22, -79], [42, -55]], glaze(0, -76, 23, color));
    polygon([[28, -58], [24, -71], [37, -57]], '#a96261');
    oval(44, seated ? -27 : -48, 2.6, 3, '#392d2a');
    clay(61, seated ? -19 : -38, 16, 11, mix(color, 18));
    for (const dx of [57, 65]) oval(dx, seated ? -19 : -38, 2, 2.8, '#99615d');
  });
}
function person(x, y, s, coat, prop, exchange = false) {
  place(x, y, s, () => {
    oval(0, 0, 35, 9, '#4b342535');
    for (const dx of [-13, 5]) {
      block(dx, -46, 12, 43, '#4d5963', 4); block(dx - 3, -8, 16, 9, '#4d382b', 4);
    }
    block(-19, -91, 37, 49, coat, 10);
    const serving = exchange && prop === 'chef';
    const freeHand = serving ? [-38,-64] : [-25,-48];
    const nearHand = exchange ? [38,-54] : [25,-49];
    line([[-13,-83],[-26,-62],freeHand], mix(coat, -15), 11);
    line([[12,-83],[25,-62],nearHand], coat, 11);
    clay(...freeHand,6,7,'#c48a62'); clay(...nearHand,6,7,'#c48a62');
    clay(0,-106,17,21,'#c28b65');
    oval(0,-116,17,11,'#3e312d');
    if (prop === 'hat' || prop === 'crop') {
      clay(0,-121,23,5,'#b58c50'); clay(0,-127,14,9,'#b99354');
    } else if (prop === 'chef') {
      block(-13,-138,26,15,'#f8e9cb',5); clay(0,-137,17,8,'#f3e6cf');
      rect(-10,-86,20,37,'#eadcc5',3);
    }
    const gaze = exchange ? 7 : 0;
    oval(gaze-6,-106,1.5,2,'#372b27'); oval(gaze+6,-106,1.5,2,'#372b27');
    line([[gaze-4,-98],[gaze,-97],[gaze+4,-98]], '#985a4b', 1.2);
    if (prop === 'crate') block(11,-61,34,24,'#b5894e',4);
    if (prop === 'crop') cabbage(24,-52,.45);
    if (prop === 'chef') {
      const [px,py] = serving ? [-40,-70] : [27,-51];
      clay(px,py,17,5,'#f1e4c8'); clay(px-2,py-5,10,5,'#b87536');
      if (serving) mound(px+9,py-4,'cabbage',.13);
    }
    if (prop === 'eggs') { block(12,-61,33,14,'#a17d5f',3); for (let j = 0; j < 3; j++) egg(18 + j * 8,-63,.28); }
  });
}
function barn(stage) {
  rect(0, 150, 540, 263, glaze(0, 150, 263, '#b89878'));
  for (let x = 1; x < 540; x += 70) line([[x, 154], [x, 389]], '#a18263', 3);
  block(358, 181, 140, 104, '#6a513b');
  rect(365, 188, 126, 90, '#b0c3ad', 4);
  polygon([[365,250],[401,224],[438,251],[471,225],[491,241],[491,278],[365,278]], '#81996c');
  line([[427,190],[427,277]], '#756045', 5); line([[366,235],[490,235]], '#756045', 5);
  rect(0, 380, 540, 160, glaze(0, 380, 160, '#a78157'));
  for (let i = 0; i < 130; i++) {
    const x = rng(i * 7) * 540, y = 384 + rng(i * 7 + 1) * 156;
    line([[x, y], [x + 5 + rng(i * 7 + 2) * 16, y - 4]], i % 2 ? '#c59c64' : '#7e6449', 1.6);
  }
  for (const yy of [307, 343]) block(0, yy, 540, 9, '#8a674e', 4);
  for (const xx of [37, 178, 344, 506]) block(xx, 284, 13, 105, '#89664e', 3);
  if (stage < 2) {
    pig(171, 445, 1.64, false, true);
    if (stage === 0) pig(375, 466, .88, true);
    else pig(342, 452, -.96);
  } else {
    person(122, 444, 1.12, '#637a71', 'crate');
    block(157, 416, 123, 30, '#746e65', 7); oval(218, 417, 56, 8, '#a98757');
    pig(390, 444, -1.16, false, true);
  }
}

function hills(sky = '#83b6cf', hill = '#8aab68') {
  rect(0, 151, 540, 179, glaze(0, 151, 179, sky));
  for (const [x, y, s] of [[77, 198, .75], [249, 185, .52], [425, 211, 1]]) {
    place(x, y, s, () => {
      clay(0,0,33,8,'#f2e5c6'); clay(-12,-4,14,9,'#f8ebcc'); clay(6,-8,15,12,'#f5e8cc');
    });
  }
  for (let i = 0; i < 7; i++) clay(i * 89, 281, 121, 37 + rng(i + 33) * 23, mix(hill, i % 2 ? -8 : 4));
}
function wheel(x, y, s) {
  clay(x,y,s,s,'#44403d'); clay(x,y,s*.57,s*.57,'#ded1ac'); oval(x,y,s*.19,s*.19,'#786f60');
}
function vehicle(kind, x, y, s = 1) {
  place(x, y, s, () => {
    if (kind === 'truck' || kind === 'grain') {
      if (kind === 'grain') {
        clay(-24,-38,36,10,'#8e805e');
        block(-62,-36,78,22,'#d8d0bd',4);
        line([[-56,-27],[9,-27]], '#ada58b', 2);
      } else block(-62,-50,78,36,'#d8d0bd',4);
      block(15,-58,35,47,'#e6dbbb',7);
      block(27,-52,18,17,'#789398',3); block(-67,-21,120,10,'#555c5a',3);
      wheel(-43,-11,15); wheel(32,-11,15);
    } else {
      block(-56,-46,104,30,'#aa4837',8);
      block(-43,-96,48,61,'#a34837',5); block(-35,-88,31,30,'#74979f',3);
      if (kind === 'combine') {
        block(4,-75,89,34,'#bd533c',6);
        line([[44,-73],[69,-101],[141,-100],[141,-89]], '#a54f3b', 10);
        block(-102,-31,57,16,'#a24838',4);
        for (let i = 0; i < 5; i++) line([[-100 + 10*i,-24],[-104 + 10*i,-12]], '#534239', 3);
      } else {
        line([[8,-59],[8,-77]], '#58493f', 6); block(-119,-21,57,11,'#846d48',3);
        for (let i = 0; i < 5; i++) line([[-115 + 10*i,-15],[-114 + 10*i,-5]], '#594739', 3);
      }
      wheel(-28,-15,28); wheel(37,-10,17);
    }
  });
}
function cabbage(x,y,s) {
  place(x,y,s,() => {
    clay(0,0,25,19,'#749552');
    clay(-8,-3,17,15,'#95ad61',-.4); clay(9,-3,17,15,'#a1b46d',.5); clay(0,-6,12,12,'#b7c681');
    line([[-17,2],[-8,-3],[-4,-11]], '#718a55', 1.5);
    line([[17,1],[9,-1],[4,-10]], '#879e60', 1.5);
  });
}
function field(kind) {
  hills();
  const golden = kind === 'wheat', green = kind === 'cabbage';
  rect(0, 270, 540, 270, glaze(0, 270, 270, golden ? '#cc9e4b' : '#8a633f'));
  for (let row = 0; row < 11; row++) {
    const y = 281 + row * row * 2.55;
    if (!golden) clay(260, y, 310, 4 + row * .78, green ? '#708849' : '#8b6648');
    for (let i = 0; i < 34; i++) {
      const x = i * 16.7 - 5 + rng(row * 34 + i) * 12;
      if (green && row < 10) {
        if (i % 2 === row % 2) cabbage(x,y,.16 + row * .074);
      } else if (golden) {
        line([[x, y + 9], [x + 2, y - row * 1.5]], '#b18039', 1.2);
        oval(x + 2, y - row * 1.5, 3.1, 1.4 + row * .15, i % 2 ? '#deb55d' : '#eac474', -.6);
      } else if (i % 4 === 1) oval(x,y,4,1.6,'#b09365');
    }
  }
  if (golden) {
    vehicle('combine',158,393,1.25); vehicle('grain',369,449,1.16);
    for (let i=0; i<96; i++) oval(330 + rng(i*11) * 12, 286 + rng(i*11+1) * 114,1.4,2.2,'#f2cf80');
    sack(466,479,'밀가루',.9);
  } else if (green) {
    person(115,429, .92, '#657b67','crop'); person(308,491,1.13,'#72909c','crop');
    block(355,456,81,38,'#af894f',5); for (let i=0; i<3; i++) cabbage(370+23*i,454,.5);
    vehicle('truck',430,339,.64);
  } else vehicle('tractor',284,432,1.45);
}
function sack(x,y,word,s) {
  place(x,y,s,() => {
    clay(0,5,38,32,'#c39c63'); clay(0,-25,21,9,'#d0b684');
    line([[-20,-23],[20,-23]], '#8b694c',3); label(word,0,14,17);
  });
}
function egg(x,y,s) { place(x,y,s,() => clay(0,0,15,20,'#e3c8a2',.26)); }
function hen(x,y,s) {
  place(x,y,s,() => {
    line([[-11,12],[-8,27],[-17,28]],'#ab7845',4); line([[9,12],[12,28],[21,29]],'#ab7845',4);
    clay(-19,1,19,12,'#9e684b',.7); clay(0,0,34,23,'#b77f58'); clay(-10,1,18,13,'#a16948');
    clay(23,-19,15,20,'#caa075'); clay(20,-38,8,6,'#ad4f3a');
    polygon([[33,-26],[45,-20],[33,-17]],'#d1a054'); oval(28,-24,2.3,2.7,'#44312b');
  });
}
function eggStages() {
  hen(134,231,1.05); egg(191,259,.8);
  block(347,221,89,38,'#a98f72',6);
  for(let i=0; i<4; i++) egg(361+i*19,225,.64);
  arrow(218,231,315,231); arrow(346,291,202,365); arrow(224,422,319,422);
  bowl(148,414,'#bcac8b','#e9c77e',.95); clay(151,405,19,10,'#d99635');
  bowl(386,414,'#bcac8b','#dea440',.95);
  line([[424,369],[394,400]], '#6b6b5d',6); oval(386,407,11,4,'#bc843f',-.45);
  for (const [s,x,y] of [['닭',144,292],['달걀 선별',390,292],['달걀 깨기',148,470],['달걀물',389,470]]) label(s,x,y,19);
}
function tomato(x,y,s) {
  place(x,y,s,() => {
    clay(0,0,27,25,'#b24e37');
    polygon([[-17,-17],[-11,-23],[-1,-21],[4,-35],[8,-21],[19,-22],[15,-16],[1,-15]],'#688650');
  });
}
function vine(ripe) {
  ctx.beginPath(); ctx.moveTo(-5,509); ctx.bezierCurveTo(159,489,86,315,244,255);
  ctx.strokeStyle='#688450'; ctx.lineWidth=11; ctx.stroke();
  for (const [x,y,s,a] of [[60,472,1,-.4],[103,389,1,.7],[138,346,.71,.4],[191,294,.79,-.7]]) {
    place(x,y,s,() => {
      clay(0,0,30,16,'#7b9a58',a); line([[-18, 7],[17,-7]],'#60824b',2);
    });
  }
  if (!ripe) {
    for(let i=0;i<6;i++) {
      const a=i*Math.PI/3; clay(250+Math.cos(a)*27,249+Math.sin(a)*27,29,12,'#dcb64d',a);
    }
    clay(250,249,15,14,'#b88041');
    for(let i=0;i<14;i++) oval(240+rng(i*4)*20,241+rng(i*4+1)*17,2,1.3,'#e5b861');
  } else {
    tomato(248,253,1.43); tomato(182,296,.83); arrow(287,266,337,299);
    bowl(397,341,'#666861','#8d4b34',.91);
    line([[438,343],[477,336]], '#68655c',9); arrow(399,377,399,404);
    bowl(398,447,'#d7bc96','#87452e',.85);
    label('소스',398,497);
  }
}
function steel() {
  rect(0,153,540,121,glaze(0,153,121,'#b7b9ae'));
  rect(0,273,540,267,glaze(0,273,267,'#7b837f'));
  line([[0,273],[540,273]],'#666a64',3);
}
function tenderize() {
  steel();
  block(57,310,428,143,'#b69460',12);
  cutlet(141,359,'raw',.69); cutlet(269,398,'raw',.59); cutlet(377,378,'raw',.56);
  line([[345,310],[454,250]],'#715f4b',20); line([[345,307],[452,247]],'#a78b62',13);
  place(337,315,1,() => { ctx.rotate(-.38); block(-18,-24,35,51,'#9fa5a0',6); block(-24,18,47,11,'#a4a8a2',3); });
  line([[46,389],[29,412]],'#634734',12);
  polygon([[46,383],[93,333],[111,338],[55,399]],glaze(0,333,66,'#c1c8bc'));
}
function breadRoom() {
  rect(0,149,540,391,glaze(0,149,391,'#654632',17));
  rect(0,422,540,118,glaze(0,422,118,'#51392c'));
  clay(84,206,29,29,'#c9ae7c'); line([[83,188],[83,207],[95,211]],'#694b36',3);
  block(332,237,184,236,'#93928a',10);
  block(344,304,160,112,'#594c42',4);
  rect(355,317,139,86,glaze(0,317,86,'#9b6b44'),5);
  line([[358,309],[489,309]],'#c2b5a1',4);
  for(let i=0;i<3;i++) clay(359+i*24,269,7,7,'#655952');
  block(30,353,274,24,'#a18056',5);
  for (const x of [48,272]) block(x,371,17,111,'#866545',4);
  block(58,313,91,37,'#ad763e',11); block(73,318,69,31,'#e3bc7c',9);
  block(177,274,82,68,'#8a938e',7);
  clay(216,272,42,11,'#b4b6a5');
  block(217,329,80,21,'#747d75',5);
  for(let i=0;i<35;i++) oval(226+rng(i*3)*61,335+rng(i*3+1)*7,2,1.5,'#d9af6a');
  sack(172,445,'빵가루',.88);
}
function delivery(stage) {
  const sea = stage < 2 ? '#27354c' : '#ccddcc';
  rect(0,0,540,540,glaze(0,0,540,sea,13));
  function terrain(day) {
    for (const [dx,dy,color] of [[6,8,day ? '#507879' : '#151d2f'], [0,0,day ? '#c3be7e' : '#69768b']]) {
      for (const p of korea) polygon(p.map(([x,y]) => [x+dx,y+dy]), color);
    }
    for (const [x,y,s] of [[309,225,1.5],[318,255,1.3],[326,283,1.4],[317,309,1.2],[302,334,1.1],[319,358,.9],[288,366,.9]]) {
      polygon([[x-12*s,y+8*s],[x,y-12*s],[x+12*s,y+8*s]],day ? '#97a365' : '#89969c');
      polygon([[x,y-12*s],[x+13*s,y+8*s],[x+3*s,y+4*s]],day ? '#738b65' : '#586c7b');
    }
    const destinations = [[231,274],[266,373],[321,376]];
    const paths = [[[231,274],[238,230],[242,210]], [[266,373],[275,338],[250,274],[242,210]], [[321,376],[320,351],[301,306],[263,259],[242,210]]];
    paths.forEach((p,i) => {
      line(p, ['#d98454','#b7b360','#dbb36d'][i],3);
      const [x,y]=destinations[i]; clay(x,y,4,4,'#b36b43');
      const idx = stage === 2 ? p.length - 1 : Math.min(stage, p.length - 2);
      const [sx,sy] = p[idx];
      const [nx] = p[Math.min(idx+1, p.length - 1)];
      vehicle('truck',sx + (stage === 2 ? i*12 : 0),sy+4,nx < sx ? -.18 : .18);
    });
    clay(242,210,7,7,'#b85b44');
    label('서울',210,200,18,day ? ink : cream);
    label('제주',211,493,17,day ? ink : cream);
  }
  if (stage === 1) {
    terrain(false);
    ctx.save(); ctx.beginPath(); ctx.moveTo(435,0); ctx.lineTo(540,0); ctx.lineTo(540,540); ctx.lineTo(141,540); ctx.closePath(); ctx.clip();
    rect(0,0,540,540,glaze(0,0,540,'#ccddcc',13)); terrain(true); ctx.restore();
  } else terrain(stage === 2);
  const mapInk = stage === 2 ? ink : cream;
  label('산지와 배송 경로 예시',31,149,16,mapInk,'left');
  label('N',478,184,16,stage === 0 ? cream : ink);
  line([[478,210],[478,194]],stage === 0 ? cream : ink,2);
}
function cuttingBoard() {
  steel(); rect(0,151,540,389,glaze(0,151,389,'#9ea8aa'));
  block(31,207,333,273,'#be9b66',20);
  for (let i=0;i<22;i++) {
    const x=43+rng(i*4)*278,y=220+rng(i*4+1)*240;
    line([[x,y],[x+16,y-1],[x+22,y]], '#ad8b58',1.2);
  }
  cabbage(112,290,1.72); mound(243,331,'cabbage',1.41);
  polygon([[68,413],[215,383],[231,391],[77,435]],glaze(0,383,47,'#cdd2c7'));
  line([[223,390],[299,373]],'#4c463e',16); oval(286,376,2.5,2.5,'#c0b298');
  clay(443,403,70,51,'#666f69');
  bowl(443,374,'#aaa99b','#574f47',1.23); mound(445,376,'rice',1.19);
  clay(452,293,52,28,'#858b7c',-.19); clay(453,289,41,18,'#a9a899',-.19);
  rect(428,418,32,9,'#c28354',3);
}
function breading() {
  steel();
  const xs = [95,270,445];
  for (const [i,fill] of ['#eae0c4','#d8a34a','#c39965'].entries()) {
    const x=xs[i]; block(x-68,303,136,121,'#a3a49a',14); rect(x-61,308,122,101,fill,12);
    cutlet(x,357,['flour','egg','crumb'][i],.49);
    label(['밀가루','달걀물','빵가루'][i],x,475,22,cream);
    if (i<2) arrow(x+74,355,x+100,355);
  }
}
function frying() {
  steel();
  block(23,303,495,158,'#565c59',13); block(35,313,260,142,'#aaa797',12);
  rect(44,320,241,119,glaze(0,320,119,'#aa803d'),10);
  cutlet(159,373,'crumb',.65);
  for(let i=0;i<130;i++) {
    const a=rng(i*4)*2*Math.PI,r=.76+rng(i*4+1)*.38;
    oval(159+Math.cos(a)*83*r,373+Math.sin(a)*44*r,1+rng(i*4+2)*3.5,1.7,i%2 ? '#dec58b' : '#c29759');
  }
  block(313,309,153,103,'#6b6c61',9);
  for(let x=320;x<=454;x+=8) line([[x,311],[x,413]],'#b5b3a2');
  for(let y=315;y<=410;y+=9) line([[318,y],[461,y]],'#b5b3a2');
  line([[464,326],[515,309]],'#9a9888',6);
  cutlet(391,357,'gold',.56);
  rect(32,466,475,17,'#454943',3);
  clay(414,483,11,11,'#4c4b44'); clay(459,483,11,11,'#4c4b44');
}
function shop() {
  hills('#89b6c3','#929d78');
  rect(0,371,540,77,'#bab29b'); rect(0,445,540,95,'#777a78');
  for(let x=16;x<540;x+=90) rect(x,496,49,4,'#e7dbc1',2);
  for(const [x,y,w,h] of [[0,257,82,138],[455,246,85,150]]) block(x,y,w,h,'#c8aa8a',4);
  block(69,220,397,191,'#d7bf9b',9);
  block(92,281,345,116,'#638477',7);
  for(const x of [100,166,233]) {
    rect(x,292,58,94,'#a6b9a8',5); line([[x+5,346],[x+47,300]],'#c1cebd',3);
  }
  rect(319,290,66,107,'#435e54',6); rect(328,299,49,67,'#a5b8a6',4);
  clay(373,375,3.5,3.5,'#eddbad');
  block(90,219,354,46,'#547364',7); rect(100,225,334,33,'#4c6859',5);
  label('경양식 돈까스',267,250,25,'#fff2d2');
  for(const x of [104,427]) clay(x,230,2.8,2.8,'#adab88');
  person(307,428,.68,'#ac6f5d');
  vehicle('truck',484,456,-.58);
}
function lineup() {
  const roles = [['#6f8478','hat'],['#a76c4c','hat'],['#868778','eggs'],
    ['#657d70','crop'],['#758b9b','crate'],['#b07958','chef']];
  for(const [i,[color,prop]] of roles.entries()) {
    person(59 + i*84,411,1.05,color,prop);
  }
}
function handoff() {
  block(217,330,102,57,'#b5894e',7);
  polygon([[218,331],[235,317],[313,317],[319,331]],'#d8b178');
  rect(263,318,13,30,'#ebcc8e',2);
  rect(278,348,25,15,'#f3dfb3',3);
  person(154,465,2.18,'#758b9b',null,true);
  person(381,465,-2.18,'#b07958','chef',true);
}

const scenes = [
  [0, '', '돈까스 한 접시가 만들어지는 과정', () => plate()],
  [64, '', '재료 하나씩 살펴보기', diagram],
  [128, '농장에서', '새끼 돼지가 태어나요.', () => barn(0)],
  [192, '농장에서', '새끼 돼지가 태어나요.', () => barn(1)],
  [256, '사육하는 동안', '돼지는 사료와 물을 먹고 자라요.', () => barn(2)],
  [320, '씨를 뿌릴 때', '밀가루와 빵가루의 시작은 밀밭이에요.', () => field('sow')],
  [384, '달걀 준비', '달걀을 깨서 노른자와 흰자를 섞어요.', eggStages],
  [448, '소스 재료', '이 집 소스에 넣을 토마토예요.', () => vine(false)],
  [512, '소스 재료', '익은 토마토를 넣고 소스를 끓여요.', () => vine(true)],
  [576, '밀을 거둘 때', '밀을 거두고 낟알을 빻아 가루로 만들어요.', () => field('wheat')],
  [640, '등심 손질', '등심을 썰고 두드려 두께를 고르게 해요.', tenderize],
  [704, '양배추 수확', '곁들일 양배추도 밭에서 거둬요.', () => field('cabbage')],
  [768, '빵가루 준비', '식힌 빵을 잘게 부숴 빵가루를 만들어요.', breadRoom],
  [832, '가게로 가는 길', '재료를 실은 차가 출발해요.', () => delivery(0)],
  [896, '가게로 가는 길', '재료는 각기 다른 곳에서 출발해요.', () => delivery(1)],
  [960, '가게로 가는 길', '재료가 서울의 동네 돈까스집에 모여요.', () => delivery(2)],
  [1024, '곁들임 준비', '양배추를 채 썰고 밥을 지어요.', cuttingBoard],
  [1088, '주문이 들어오면', '밀가루, 달걀물, 빵가루 순서로 입혀요.', breading],
  [1152, '튀기기', '빵가루를 입힌 등심을 노릇하게 튀겨요.', frying],
  [1216, '담아 내기', '양배추와 밥을 곁들이고 소스를 얹어요.', () => plate(false,true)],
  [1280, '', '점심시간.', shop],
  [1344, '', '한 접시에 여러 사람의 손길이 담겨요.', lineup],
  [1408, '', '누군가 기르고, 나르고, 요리했어요.', handoff],
  [1472, '', '바삭한 한 입이 되기까지.', () => plate(true)],
  [1536, '', '한 끼에 담긴 시간과 정성\n음식은 소중한 자원이에요.', () => plate(true)],
];

function draw(i) {
  const [,marker,caption,art] = scenes[i];
  ctx.setTransform(2,0,0,2,0,0);
  rect(0,0,540,540,glaze(0,0,540,paper,12));
  art();
  texture();
  const night = i === 13 || i === 14;
  if (marker) {
    label(marker,31,42,21,night ? '#eec6aa' : red,'left');
    line([[31,48],[31 + ctx.measureText(marker).width,48]],night ? '#eec6aa' : red,2);
  }
  caption.split('\n').forEach((s,j) => label(s,31,(marker ? 87 : 67)+j*42,marker ? 25 : 31,night ? cream : ink,'left'));
}

async function start() {
  await document.fonts.load('31px Storyboard');
  await document.fonts.ready;
  const params = new URLSearchParams(location.search);
  if (params.has('export')) {
    const exportData = document.createElement('pre');
    exportData.id = 'export';
    exportData.hidden = true;
    exportData.textContent = JSON.stringify(scenes.map(([frame, marker, caption],i) => {
      draw(i);
      return {frame, marker, caption, png: canvas.toDataURL().split(',')[1]};
    }));
    document.body.append(exportData);
  } else {
    let index = 0;
    const show = () => {
      draw(index);
      byId('counter').value = `${String(index + 1).padStart(2,'0')} / ${scenes.length}`;
      byId('prev').disabled = index === 0;
      byId('next').disabled = index === scenes.length - 1;
      canvas.setAttribute('aria-label', scenes[index][2]);
    };
    byId('prev').onclick = () => { index--; show(); };
    byId('next').onclick = () => { index++; show(); };
    show();
  }
}
start();
