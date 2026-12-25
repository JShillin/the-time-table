/* c: f film, p product, e pop culture. s:1 = the YouTube title gives the year away */
const RAW=`f|1952|Singin’ in the Rain|5_EVHeNEIJY|1
f|1954|Rear Window|m01YktiEZCw|1
f|1958|Vertigo|Z5jvQwwHQNY|1
f|1959|Some Like It Hot|rI_lUHOCcbc|1
f|1960|Psycho|Wz719b9QUqY|1
f|1964|Mary Poppins|YfkEQDPlb8g|1
f|1966|The Good, the Bad and the Ugly|WCN5JJY_wiA|1
f|1968|2001: A Space Odyssey|oR_e9y-bka0|0
f|1975|Jaws|U1fu_sA7XhE|1
f|1976|Rocky|3VUblDwa648|1
f|1977|Star Wars|vZ734NWnAHA|0
f|1979|Alien|LjLamj-b0I8|1
f|1982|E.T. the Extra-Terrestrial|qYAETtIIClk|1
f|1984|Ghostbusters|6hDkhw5Wkas|1
f|1985|Back to the Future|4Ym8aModXWw|0
f|1986|Top Gun|xa_z57UatDY|1
f|1990|Home Alone|jEDaVHmw7r4|1
f|1993|Jurassic Park|lc0UehYemQA|0
f|1994|Forrest Gump|bLvqoHBptjg|0
f|1995|Toy Story|v-PjgYDrg70|1
f|2001|Shrek|CwXOrWvPBPk|1
f|2003|Finding Nemo|wZdpNglLbt8|0
f|2003|Elf|gW9wRNqQ_P8|1
f|2009|Avatar|5PSNL1qE6VY|0
f|2010|Inception|YoHD9XEInc0|1
f|2013|Frozen|TbQm5doF_Uc|0
f|2018|Black Panther|xjDjIWPwcPU|0
f|2019|Avengers: Endgame|TcMBFSGVi1c|0
f|2021|Dune (the Timothée Chalamet one)|8g18jFHCLXk|0
f|2022|Top Gun: Maverick|qSqVVswa420|1
f|2023|Barbie|pBk4NYhWNMM|0
f|2024|Wicked|6COmYeLsz4c|0
p|1952|Mr. Potato Head|qB7jwxGAkms|1
p|1953|Swanson TV dinners|RnzvSEPPk6Q|0
p|1958|The Hula Hoop|9piNJinRZHM|0
p|1959|Barbie, the doll|h8-avPUxyno|1
p|1960|Etch A Sketch|fcmSnFrfxx4|1
p|1963|Easy-Bake Oven|XcY0ghee5Sc|1
p|1964|Ford Mustang|NUJAOyB69DA|1
p|1966|Twister|gkykqcE5blI|1
p|1970|Tootsie Pop “How many licks?” ad|O6rHeD5x2tI|0
p|1977|Atari 2600|tVpsVGO3NR0|1
p|1978|Simon, the electronic game|Y28gU8e6WLc|0
p|1979|Sony Walkman|zDwW0SJrp6A|0
p|1980|Rubik’s Cube (worldwide launch)|ZcYqApvg4Bc|1
p|1984|Apple Macintosh|2zfqw8nhUwA|1
p|1985|Nintendo Entertainment System (US)|cssV9F6JhbE|0
p|1989|Game Boy|53N7dJ1QDPM|1
p|1995|The first Windows with a Start button|lAkuJXGldrM|1
p|1996|Nintendo 64|pFlcqWQVVuU|0
p|1996|Tickle Me Elmo|2wf9lREtLvU|0
p|1998|Furby|PHWcBbf0Eng|0
p|2001|iPod|kN0SVBCJqLs|1
p|2006|Nintendo Wii|0p7uJp25BlE|0
p|2007|iPhone|vN4U5FqrOdQ|1
p|2008|The Snuggie|2xZp-GLMMJ0|0
p|2011|Minecraft (full release)|MmB9b5njVbA|0
p|2014|Amazon Echo|CYtb8RRj5r4|0
p|2016|Pokémon GO|2sj2iQyBTQs|0
p|2017|Fortnite Battle Royale|2gUtfBmw86Y|0
p|2020|PlayStation 5|RkC0l4iekYo|0
p|2022|Elden Ring|E3Huy2cdih0|0
p|2023|Zelda: Tears of the Kingdom|uHGShqcAHlQ|0
p|2025|Nintendo Switch 2|itpcsQQvgAQ|0
e|1952|Lucy works the chocolate factory line|NkQ58I53mjk|0
e|1953|Queen Elizabeth II is crowned|52NTjasbmgw|1
e|1955|Disneyland opens|6W8iiugY3C0|0
e|1956|Elvis sings “Hound Dog” on Ed Sullivan|aNYWl13IWhY|1
e|1963|“I Have a Dream” speech|vP4iY1TtS3s|0
e|1964|The Beatles play Ed Sullivan|jenWdylTtzs|0
e|1966|“These Boots Are Made for Walkin’” hits No. 1|SbyAZQ45uww|0
e|1969|First steps on the Moon|cwZb2mqId0A|1
e|1971|“I’d like to buy the world a Coke”|1VM2eLhvsSM|1
e|1975|Queen: “Bohemian Rhapsody”|fJ9rUzIMcZQ|0
e|1976|ABBA: “Dancing Queen”|xFrGuyw1V8s|0
e|1978|Village People: “Y.M.C.A.”|CS9OO0S5w2k|1
e|1980|The Miracle on Ice|qYscemhnf88|0
e|1981|MTV goes on the air|PJtiPRDIqtI|0
e|1983|Michael Jackson’s “Thriller” video|sOnqjkJTMaA|0
e|1987|Rick Astley: “Never Gonna Give You Up”|dQw4w9WgXcQ|0
e|1990|MC Hammer: “U Can’t Touch This”|otCpCn0l4Wo|0
e|1991|Nirvana: “Smells Like Teen Spirit”|hTWKbfoikeg|0
e|1996|Spice Girls: “Wannabe”|gJLIiF15wjQ|0
e|1998|Britney Spears: “...Baby One More Time”|C-u5WLJ9Yk4|0
e|2005|The first video ever put on YouTube|jNQXAC9IVRw|0
e|2006|“Evolution of Dance” goes viral|dMH0bHeiRNg|0
e|2007|“Charlie Bit My Finger”|_OBlgSz8sSM|0
e|2009|Susan Boyle stuns Britain’s Got Talent|RxPZh4AnWyk|1
e|2010|Old Spice: “The Man Your Man Could Smell Like”|owGykVbfgUE|0
e|2012|PSY: “Gangnam Style”|9bZkp7q19f0|0
e|2012|Felix Baumgartner jumps from the edge of space|FHtvDA0W34I|0
e|2017|“Despacito”|kJQP7kiw5Fk|0
e|2021|Perseverance lands on Mars|4czjS9h4Fpg|0
e|2023|Miley Cyrus: “Flowers”|G7KNmW9a75Y|0
e|2024|Rosé and Bruno Mars: “APT.”|ekr2nIex040|0
e|2025|“Golden” from KPop Demon Hunters|yebNIHKAC4A|0`;
/* Internet Archive clip for each card, keyed by its YouTube id. Cards with no entry sit out of the Claude deck.
   "item" opens the Archive player, whose tab shows the item's title. "item/file" opens the bare video file, for items whose title gives the year away. */
const ARC=Object.fromEntries(`5_EVHeNEIJY TheatricalTrailerForsinginInTheRain
m01YktiEZCw RearWindowTrailer
Z5jvQwwHQNY VertigoTheatricalTrailer
rI_lUHOCcbc SomeLikeItHotTrailer
Wz719b9QUqY PsychoTrailer/PsychoTrailer_360p_512kb.mp4
WCN5JJY_wiA the-good-the-bad-and-the-ugly-cemetery-scene/The%20good%2C%20the%20bad%20and%20the%20ugly%20-%20Cemetery%20Scene.ia.mp4
oR_e9y-bka0 2001ASpaceOdysseyTrailer
U1fu_sA7XhE jaws_20210915/Jaws.ia.mp4
3VUblDwa648 RockyTrailer
vZ734NWnAHA starwarsob1/Star%20Wars%20-%20Original%20Theatrical%20Trailer_x264.ia.mp4
LjLamj-b0I8 Alien-Trailer
qYAETtIIClk e.-t-trailer
6hDkhw5Wkas youtube-xlIyphh-PjE/Ghostbusters_-_Rare_VHS_Rental_Trailer-xlIyphh-PjE.mp4
4Ym8aModXWw back-to-the-future_202108/Back%20To%20The%20Future.ia.mp4
jEDaVHmw7r4 home-alone_202109/Home%20Alone.ia.mp4
lc0UehYemQA jurassic-park-teaser-35mm-open-matte/Jurassic%20Park%20teaser%2035mm%20open%20matte.mp4
bLvqoHBptjg FORRESTGUMPTrailer
v-PjgYDrg70 videoplayback_20260823_2333/videoplayback.mp4
CwXOrWvPBPk ShrekTrailer
wZdpNglLbt8 FINDINGNEMOTrailer
gW9wRNqQ_P8 ElfTrailer_420
5PSNL1qE6VY AVATARPANDORATRAILERHD1080p/AVATAR_PANDORA_TRAILER_HD_1080p.mp4
YoHD9XEInc0 INCEPTIONTrailer_201810
xjDjIWPwcPU youtube-wqyQZYlMOw0/wqyQZYlMOw0.mp4
TcMBFSGVi1c marvelstudiosavengersendgameofficialtrailer
8g18jFHCLXk youtube-9I0BogrOYe8/9I0BogrOYe8.mp4
qSqVVswa420 youtube-fJ_EM2GRlUA/fJ_EM2GRlUA.mp4
pBk4NYhWNMM barbie-main-trailer/Barbie%20_%20Main%20Trailer.mp4
RnzvSEPPk6Q 3c6ca2c62c1b4e889a8e05fbf7ef088e/3C6CA2C6-2C1B-4E88-9A8E-05FBF7EF088E.mp4
XcY0ghee5Sc vintage-jim-henson-commercial-kenners-easy-bake-oven/Vintage%20Jim%20Henson%20Commercial%20-%20Kenner%27s%20Easy%20Bake%20Oven%20720.mp4
NUJAOyB69DA xd-10374-three-months-in-a-day-with-ford-vwr-1/XD10374%2BThree%2BMonths%2BIn%2BA%2BDay%2BWith%2BFord_vwr%20%281%29.mp4
O6rHeD5x2tI tootsie-pop-classic-commercial
tVpsVGO3NR0 youtube-beSDtU0Endk/beSDtU0Endk.mp4
zDwW0SJrp6A dmbbvt00320/dmbbvt00320.mp4
ZcYqApvg4Bc youtube-_OHcaVc6ehQ/_OHcaVc6ehQ.mp4
2zfqw8nhUwA macintosh-genius-ad/Macintosh_Genius_ad.mp4
cssV9F6JhbE nintendo-commercial/Nintendo%20Commercial.mp4
53N7dJ1QDPM youtubevideo_20260221/gameboy.mp4
lAkuJXGldrM windows-95-start-me-up-commercial
pFlcqWQVVuU youtube-pfVbN4ddkkc/pfVbN4ddkkc.mp4
2wf9lREtLvU tickle-me-elmo_202506
PHWcBbf0Eng youtube-ouh2Q_-pYLQ/ouh2Q_-pYLQ.mp4
0p7uJp25BlE HQWiiWouldLikeToPlay2min
vN4U5FqrOdQ apple-i-phone-hello
MmB9b5njVbA official-minecraft-trailer_202512
2gUtfBmw86Y fortnite-battle-royale-gameplay-trailer
RkC0l4iekYo youtube-c0vV8I9Nvck
E3Huy2cdih0 youtube-K_03kFqWfqs
uHGShqcAHlQ youtube-uHGShqcAHlQ
itpcsQQvgAQ youtube-itpcsQQvgAQ
NkQ58I53mjk img-3283_202307
52NTjasbmgw youtube-xkWtA4-34VE/xkWtA4-34VE.mp4
6W8iiugY3C0 youtube--57yPRWlO7U/-57yPRWlO7U.mp4
aNYWl13IWhY Elvis_Presley_Hound_Dog_1956_OldFart
vP4iY1TtS3s I_Have_A_Dream_Speech_excerpt
jenWdylTtzs 0226_20250226_202502/0226.ia.mp4
SbyAZQ45uww these-boots-are-made-for-walkin-nancy-sinatra
cwZb2mqId0A nasa_tv-Historic_Apollo_11_Moon_Landing_Footage
fJ9rUzIMcZQ BohemianRhapsodySmall/Bohemian%20Rhapsody_Small.mp4
xFrGuyw1V8s abba-dancing-queen-official-music-video-remastered
CS9OO0S5w2k village-people-ymca_202502/Village%20People%20-YMCA.ia.mp4
qYscemhnf88 youtube-qYscemhnf88
PJtiPRDIqtI mtv_20230801/MTV.ia.mp4
sOnqjkJTMaA michael-jackson-thriller-official-video
dQw4w9WgXcQ rick-astley-never-gonna-give-you-up-video_202012
otCpCn0l4Wo mc-hammer-u-cant-touch-this/MC%20Hammer%20U%20Can%27t%20Touch%20This.ia.mp4
hTWKbfoikeg nirvana-smells-like-teen-spirit_202012
gJLIiF15wjQ SpiceGirlsWannabeOfficialMusicVideo360
C-u5WLJ9Yk4 britney-spears-...-baby-one-more-time-official-video_202512
jNQXAC9IVRw jNQXAC9IVRw
dMH0bHeiRNg EvolutionOfDance
_OBlgSz8sSM charlie-bit-my-finger-again_202106
9bZkp7q19f0 PSYGANGNAMSTYLEMV
FHtvDA0W34I youtube-dYw4meRWGd4
kJQP7kiw5Fk LuisFonsiDespacitoFt.DaddyYankee_20180129
4czjS9h4Fpg youtube-4czjS9h4Fpg
G7KNmW9a75Y miley-cyrus-flowers_202302
yebNIHKAC4A golden-official-lyric-video-kpop-demon-hunters-sony-animation_202511`.split('\n').map(l=>l.split(' ')));
/* Clips that still give the year away in their address or on screen: Elvis, Windows 95. */
const YEARLINK=new Set(['aNYWl13IWhY','lAkuJXGldrM']);
/* Video files for the plain "item" entries above. The hosted game plays the file itself in the visor, so names and years here are never shown. */
const FILE=Object.fromEntries(`TheatricalTrailerForsinginInTheRain/SinginInTheRain-1952Trailer.mp4
RearWindowTrailer/RearWindowTrailer.mp4
VertigoTheatricalTrailer/vertigo1958trailer.mp4
SomeLikeItHotTrailer/SomeLikeItHotTrailer.mp4
2001ASpaceOdysseyTrailer/2001ASpaceOdysseyTrailer.mp4
RockyTrailer/RockyTrailer.mp4
Alien-Trailer/Trailer-Alien.mp4
e.-t-trailer/E.T%20Trailer.ia.mp4
FORRESTGUMPTrailer/FORREST%20GUMP%20trailer.mp4
ShrekTrailer/ShrekTrailer.mp4
FINDINGNEMOTrailer/FINDING%20NEMO%20trailer.mp4
ElfTrailer_420/ElfTrailer.mp4
INCEPTIONTrailer_201810/INCEPTION%20trailer.mp4
marvelstudiosavengersendgameofficialtrailer/Marvel%20Studios%27%20Avengers-%20Endgame%20-%20Official%20Trailer.mp4
tootsie-pop-classic-commercial/Tootsie%20Pop%20Classic%20Commercial%20Long.mp4
windows-95-start-me-up-commercial/Windows%2095%20Start%20Me%20Up%20commercial.mp4
tickle-me-elmo_202506/TickleMeElmo.mp4
HQWiiWouldLikeToPlay2min/Nintendo%20-%20Wii%20would%20like%20to%20play.mp4
apple-i-phone-hello/Apple%20iPhone%20%27hello%27.ia.mp4
official-minecraft-trailer_202512/Official%20Minecraft%20Trailer.mp4
fortnite-battle-royale-gameplay-trailer/Fortnite%20Battle%20Royale%20-%20Gameplay%20Trailer.ia.mp4
youtube-c0vV8I9Nvck/c0vV8I9Nvck.mp4
youtube-K_03kFqWfqs/K_03kFqWfqs.mp4
youtube-uHGShqcAHlQ/uHGShqcAHlQ.ia.mp4
youtube-itpcsQQvgAQ/Nintendo%20Switch%202%20%E2%80%93%20First-look%20trailer%20%5BitpcsQQvgAQ%5D.mp4
img-3283_202307/IMG_3283.mp4
Elvis_Presley_Hound_Dog_1956_OldFart/Elvis_Presley_Hound_Dog_1956_OldFart.mp4
I_Have_A_Dream_Speech_excerpt/I_Have_A_Dream_Speech_excerpt.mp4
these-boots-are-made-for-walkin-nancy-sinatra/These%20Boots%20Are%20Made%20for%20Walkin%27-Nancy%20Sinatra%20-.mp4
nasa_tv-Historic_Apollo_11_Moon_Landing_Footage/Historic_Apollo_11_Moon_Landing_Footage.mp4
abba-dancing-queen-official-music-video-remastered/Abba%20-%20Dancing%20Queen%20%28Official%20Music%20Video%20Remastered%29.mp4
youtube-qYscemhnf88/qYscemhnf88.mp4
michael-jackson-thriller-official-video/Michael%20Jackson%20-%20Thriller%20%28Official%20Video%29.mp4
nirvana-smells-like-teen-spirit_202012/Nirvana%20-%20Smells%20Like%20Teen%20Spirit%20%28Official%20Music%20Video%29.ia.mp4
SpiceGirlsWannabeOfficialMusicVideo360/Spice%20Girls%20-%20Wannabe%20%28Official%20Music%20Video%29-360.mp4
britney-spears-...-baby-one-more-time-official-video_202512/Britney%20Spears%20-%20...Baby%20One%20More%20Time%20%28Official%20Video%29.mp4
jNQXAC9IVRw/videoplayback%202.mp4
EvolutionOfDance/Evolution%20of%20Dance.mp4
charlie-bit-my-finger-again_202106/yt1s.com%20-%20Charlie%20bit%20my%20finger%20%20again%20.ia.mp4
PSYGANGNAMSTYLEMV/1-Psy-GangnamStyleM-v.mp4
youtube-dYw4meRWGd4/dYw4meRWGd4.ia.mp4
LuisFonsiDespacitoFt.DaddyYankee_20180129/Luis_Fonsi_-_Despacito_ft._Daddy_Yankee.mp4
youtube-4czjS9h4Fpg/4czjS9h4Fpg.mp4
miley-cyrus-flowers_202302/MileyCyrus_Flowers.mp4
golden-official-lyric-video-kpop-demon-hunters-sony-animation_202511/%E2%80%9CGolden%E2%80%9D%20Official%20Lyric%20Video%20%20KPop%20Demon%20Hunters%20%20Sony%20Animation.mp4`.split('\n').map(f=>[f.split('/')[0],f]));
const CARDS=RAW.split('\n').map((l,id)=>{const[c,y,n,v,s]=l.split('|');return{id,c,y:+y,n,v,s:+s,a:ARC[v],m:ARC[v]?.includes('/')?ARC[v]:FILE[ARC[v]],sp:YEARLINK.has(v)}});
