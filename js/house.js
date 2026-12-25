/* shared words, colours and symbols. Loaded first; plain globals. */
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt()+';');
const CATS={f:'Films',p:'Products',e:'Pop culture'};
const ICON={f:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="6.5" r="2"/><circle cx="7" cy="14.5" r="2"/><circle cx="17" cy="14.5" r="2"/></svg>',
p:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M3 8l9-5 9 5v9l-9 5-9-5zM3 8l9 5 9-5M12 13v9"/></svg>',
e:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 1.5l3 7 7.500.700-5.700 5 1.700 7.300L12 17.600 5.500 21.500l1.700-7.300-5.700-5 7.500-.7z"/></svg>'};
/* the mystery card: one patch of space per category */
const MYST={f:'Mystery film',p:'Mystery product',e:'Mystery moment'};
const SKY=Array.from({length:34},(_,i)=>`<circle ${i%3?'':'class="tw" '}cx="${(i*137+23)%460}" cy="${(i*61+11)%116}" r="${[.7,1,1.6][i%3]}" fill="#fff" opacity="${[.5,.75,.95][i%3]}"/>`).join('');
const ART={
 // a film-reel moon throwing a projector beam
 f:`<linearGradient id="beam"><stop stop-color="#ffd9a0" stop-opacity="0"/><stop offset="1" stop-color="#ffd9a0" stop-opacity=".5"/></linearGradient><path d="M372 58L120-30V146z" fill="url(#beam)"/><g class="spin"><circle cx="392" cy="58" r="41" fill="#ffb685"/><circle cx="392" cy="58" r="36" fill="#7a1420"/>${[0,72,144,216,288].map(a=>`<circle cx="392" cy="36" r="9.500" fill="#ffd9a0" transform="rotate(${a} 392 58)"/>`).join('')}<circle cx="392" cy="58" r="6" fill="#ffd9a0"/></g>`,
 // a ringed planet with a parcel in orbit
 p:`<path d="M328 74A66 17 -16 0 1 456 40" fill="none" stroke="#7fe9ff" stroke-width="5" opacity=".6"/><circle cx="392" cy="58" r="35" fill="#2fa9e8"/><path d="M359 46q34 14 67 3M357 60q36 14 70 1M362 76q30 9 59 0" fill="none" stroke="#bff4ff" stroke-width="4" opacity=".55"/><path d="M392 23a35 35 0 0 1 0 70 48 48 0 0 0 0-70" fill="#04152f" opacity=".35"/><path d="M328 74A66 17 -16 0 0 456 40" fill="none" stroke="#7fe9ff" stroke-width="5" stroke-linecap="round"/><g transform="translate(330 78)" stroke="#04152f" stroke-width="1.500" stroke-linejoin="round"><path d="M0-13L13-6 0 1-13-6z" fill="#fff"/><path d="M-13-6L0 1V15L-13 8z" fill="#7fe9ff"/><path d="M13-6L0 1V15L13 8z" fill="#36b6d8"/></g>`,
 // a mirror-ball star with light rays
 e:`<g class="spin">${Array.from({length:12},(_,i)=>`<path d="M392 58l-7-88h14z" fill="${i%2?'#ff9df2':'#8fd8ff'}" opacity=".2" transform="rotate(${i*30} 392 58)"/>`).join('')}</g><circle cx="392" cy="58" r="35" fill="#d65cf0"/><path d="M392 23a35 35 0 0 1 0 70 50 50 0 0 0 0-70" fill="#1a0638" opacity=".35"/><g fill="none" stroke="#3b0b63" stroke-width="1.600"><ellipse cx="392" cy="58" rx="12" ry="35"/><ellipse cx="392" cy="58" rx="25" ry="35"/><path d="M392 23v70M357 58h70M362 41h60M362 75h60M374 28h36M374 88h36"/></g><path d="M377 41l3 7 7 3-7 3-3 7-3-7-7-3 7-3z" fill="#fff"/><path class="tw" d="M334 20l2.500 6 6 2.500-6 2.500-2.500 6-2.500-6-6-2.500 6-2.500zM446 88l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" fill="#fff"/>`};
const art=c=>`<svg class="art" viewBox="0 0 460 116" preserveAspectRatio="xMaxYMin slice" aria-hidden="true">${SKY}<g transform="translate(0 -13)">${ART[c]}</g></svg>`;
const COL=['#ff9db8','#8fdcf7','#f6d26b','#4cc9a0','#efe3d6','#7c9df2'];
const INCLAUDE=!!window.claude||/claude/.test(location.hostname);
const HOSTED=/^https?:$/.test(location.protocol)&&!INCLAUDE;   // YouTube plays in the visor and phones can join
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* one enamel colour and one suit per team, so colour is never the only cue */
const SUITNAME=['heart','spade','bell','club','moon','bolt'];
const SUIT=['M12 20.5C5 15 2.500 11.500 2.500 8.300 2.500 5.500 4.600 3.500 7.200 3.500c2 0 3.700 1.100 4.800 3 1.100-1.900 2.800-3 4.800-3 2.600 0 4.700 2 4.700 4.800 0 3.200-2.500 6.700-9.500 12.200z',
'M12 2.500c5.500 4.700 9 8 9 11.600 0 2.600-1.900 4.400-4.300 4.400-1.400 0-2.600-.6-3.500-1.700.2 2 .9 3.500 2.300 4.700H8.500c1.400-1.200 2.100-2.700 2.300-4.700-.9 1.100-2.100 1.700-3.500 1.700C4.900 18.500 3 16.700 3 14.100 3 10.500 6.500 7.200 12 2.500z',
'M12 2.500c1 0 1.800.8 1.800 1.800v.5c2.900.8 4.700 3.300 4.700 6.500 0 3.700.9 5 2.300 6.200H3.200c1.400-1.200 2.300-2.500 2.300-6.200 0-3.200 1.800-5.700 4.700-6.500v-.5c0-1 .8-1.800 1.800-1.800zM9.300 19h5.400a2.700 2.700 0 0 1-5.400 0z',
'M12 2.500a4.300 4.300 0 0 1 3.600 6.600 4.400 4.400 0 1 1-2.300 7.600c.2 2 .9 3.600 2.300 4.800H8.400c1.400-1.200 2.100-2.800 2.300-4.800a4.400 4.400 0 1 1-2.300-7.600A4.300 4.300 0 0 1 12 2.500z',
'M15.500 2.800A9.500 9.500 0 1 0 21.200 16 8 8 0 0 1 15.500 2.800z',
'M13.800 2 4.500 13.500h5.700L8.800 22l10.700-12.500h-6.300z'].map(d=>`<svg class="suit" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="${d}"/></svg>`);
