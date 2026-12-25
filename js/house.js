/* shared words, colours and symbols. Loaded first; plain globals. */
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt()+';');
const INCLAUDE=!!window.claude||/claude/.test(location.hostname);
const HOSTED=/^https?:$/.test(location.protocol)&&!INCLAUDE;   // YouTube plays in the visor and phones can join
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* ---------- categories: neon names a category ---------- */
const CATS={f:'Films',p:'Products',e:'Pop culture'};
const MYST={f:'Mystery film',p:'Mystery product',e:'Mystery moment'};
const NEON={f:'#ff5a1f',p:'#c6f21b',e:'#b57bff'};
const sign=d=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
const ICON={
 f:sign('<circle cx="12" cy="12" r="9.300"/>'+[0,1,2,3,4].map(i=>{const a=(i*72-90)*Math.PI/180;return`<circle cx="${(12+5.3*Math.cos(a)).toFixed(2)}" cy="${(12+5.3*Math.sin(a)).toFixed(2)}" r="1.900"/>`}).join('')),
 p:sign('<path d="M12 2.200 20.500 7.100v9.800L12 21.800 3.500 16.900V7.100zM12 12v9.400M12 12 3.900 7.300M12 12l8.100-4.700"/>'),
 e:sign('<path d="M12 1.600l2.700 7.700 7.700 2.700-7.700 2.700L12 22.400l-2.700-7.700L1.600 12l7.700-2.700z"/>')};
/* the pictures behind the names (file name stems in art/) */
const PIC={f:'film',p:'product',e:'pop',x:'house'};

/* ---------- teams: one enamel colour and one suit each, so colour is never the only cue ---------- */
const COL=['#ff9db8','#8fdcf7','#f6d26b','#4cc9a0','#efe3d6','#7c9df2'];
const SUITNAME=['heart','spade','bell','club','moon','bolt'];
const SUITPATH=['M12 20.5C5 15 2.500 11.500 2.500 8.300 2.500 5.500 4.600 3.500 7.200 3.500c2 0 3.700 1.100 4.800 3 1.100-1.900 2.800-3 4.800-3 2.600 0 4.700 2 4.700 4.800 0 3.200-2.500 6.700-9.500 12.200z',
'M12 2.500c5.500 4.700 9 8 9 11.600 0 2.600-1.900 4.400-4.300 4.400-1.400 0-2.600-.6-3.500-1.700.2 2 .9 3.500 2.300 4.700H8.500c1.400-1.200 2.100-2.700 2.300-4.700-.9 1.100-2.100 1.700-3.500 1.700C4.900 18.500 3 16.700 3 14.100 3 10.500 6.500 7.200 12 2.500z',
'M12 2.500c1 0 1.800.8 1.800 1.800v.5c2.900.8 4.700 3.300 4.700 6.500 0 3.700.9 5 2.300 6.200H3.200c1.400-1.200 2.300-2.500 2.300-6.200 0-3.200 1.800-5.700 4.700-6.500v-.5c0-1 .8-1.800 1.800-1.800zM9.300 19h5.400a2.700 2.700 0 0 1-5.400 0z',
'M12 2.500a4.300 4.300 0 0 1 3.600 6.600 4.400 4.400 0 1 1-2.300 7.600c.2 2 .9 3.600 2.300 4.800H8.400c1.400-1.200 2.100-2.800 2.300-4.800a4.400 4.400 0 1 1-2.300-7.600A4.300 4.300 0 0 1 12 2.500z',
'M15.500 2.800A9.500 9.500 0 1 0 21.200 16 8 8 0 0 1 15.500 2.800z',
'M13.800 2 4.500 13.500h5.700L8.800 22l10.700-12.500h-6.300z'];
const SUIT=SUITPATH.map(d=>`<svg class="suit" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="${d}"/></svg>`);
/* a team's enamel chip, straight on. The sheen gradients live once in index.html (#ce, #cs) */
const chip=(i,cls='')=>`<svg class="tok ${cls}" viewBox="0 0 100 104" style="color:${COL[i]}" aria-hidden="true"><ellipse cx="50" cy="55" rx="47" ry="47" fill="#0b040a"/><circle cx="50" cy="53" r="47" fill="currentColor"/><circle cx="50" cy="53" r="47" fill="#2a0f1c" opacity=".5"/><circle cx="50" cy="50" r="47" fill="currentColor"/><g fill="#33101f">${[0,60,120,180,240,300].map(a=>`<path d="M41.500 3.900A47 47 0 0 1 58.500 3.900L56.700 13.600A37 37 0 0 0 43.300 13.600z" transform="rotate(${a} 50 50)"/>`).join('')}</g><circle cx="50" cy="50" r="47" fill="url(#ce)"/><circle cx="50" cy="50" r="33.500" fill="#4a2a14"/><circle cx="50" cy="49.600" r="33.500" fill="none" stroke="#ffe7b8" stroke-width="2.400"/><circle cx="50" cy="50" r="31" fill="currentColor"/><circle cx="50" cy="50" r="31" fill="url(#cs)"/><g transform="translate(26 26) scale(2)"><path d="${SUITPATH[i]}" fill="#fff" opacity=".55" transform="translate(0 .7)"/><path d="${SUITPATH[i]}" fill="#2a1020"/></g></svg>`;

/* ---------- small line icons, one weight ---------- */
const ic=d=>`<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.300" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
const IC={up:ic('<path d="M12 19V5M6 11l6-6 6 6"/>'),down:ic('<path d="M12 5v14M6 13l6 6 6-6"/>'),left:ic('<path d="M19 12H5M11 6l-6 6 6 6"/>'),right:ic('<path d="M5 12h14M13 6l6 6-6 6"/>'),
 x:ic('<path d="M7 7l10 10M17 7 7 17"/>'),plus:ic('<path d="M12 6v12M6 12h12"/>'),
 sound:ic('<path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500zM15.500 9.200a4 4 0 0 1 0 5.600M18.300 6.500a7.800 7.800 0 0 1 0 11"/>'),mute:ic('<path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500zM16 9.500l5 5M21 9.500l-5 5"/>'),
 full:ic('<path d="M9 4H4v5M15 4h5v5M9 20H4v-5M15 20h5v-5"/>'),door:ic('<path d="M14 4H6v16h8M11 12h10M17.500 8.500 21 12l-3.500 3.500"/>'),
 phone:ic('<rect x="7" y="2.500" width="10" height="19" rx="2.500"/><path d="M11 18.500h2"/>'),swap:ic('<path d="M4 8.500h13M13.500 5l3.500 3.500-3.500 3.500M20 15.500H7M10.500 12 7 15.500l3.500 3.500"/>'),lock:ic('<rect x="5" y="11" width="14" height="9.500" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
 play:'<svg class="ic tri" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.500 3.600c0-1 1.100-1.600 2-1.100l12 7.900c.8.500.8 1.700 0 2.200l-12 7.900c-.9.600-2 0-2-1z" transform="translate(-.8 .5)"/></svg>'};
/* a key is a cap standing in a brass-lined well; the words sit on the cap */
const cap=(txt,icon='')=>`<span class="cap">${icon}<span>${txt}</span></span>`;
/* the clock's missing hand: stands in for art/prize.webp */
const HAND='<path d="M50 3c4 9 7 20 7 29 0 5-2 9-4 12l2 40a5 5 0 1 1-10 0l2-40c-2-3-4-7-4-12 0-9 3-20 7-29z"/><circle cx="50" cy="84" r="9"/>';
