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
e|2025|“Golden” from KPop Demon Hunters|yebNIHKAC4A|0
f|1950|Sunset Boulevard|TVi1NlYBljU|0
f|1951|Alice in Wonderland|KLIqErnQCuw|1
f|1953|Roman Holiday|2vm2FdHg7Io|0
f|1955|Rebel Without a Cause|wXRgAXU1-T4|0
f|1956|The Ten Commandments|KBzbyIPWVT4|0
f|1956|Forbidden Planet|_jnHydCeYcc|0
f|1957|12 Angry Men|TEN-2uTi2c0|1
f|1959|Sleeping Beauty|CfsyUyi_FJM|0
f|1959|North by Northwest|ek7T9Gyl_J4|0
f|1961|Breakfast at Tiffany’s|KlZ4fYqjGJI|0
f|1961|One Hundred and One Dalmatians|x4Nkw59KFBw|0
f|1962|Lawrence of Arabia|_AznzZAlwVA|0
f|1962|To Kill a Mockingbird|KR7loA_oziY|1
f|1963|The Great Escape|8No6XGbvr0w|0
f|1965|The Sound of Music|ygyK0HStjwg|0
f|1967|The Graduate|6cKafIqhEvk|0
f|1967|The Jungle Book|kxJlYHxm9CM|0
f|1969|Butch Cassidy and the Sundance Kid|YdJW2UxvSFQ|0
f|1971|Willy Wonka & the Chocolate Factory|2WKPKnggJqk|0
f|1972|The Godfather|UaVTIH8mujA|0
f|1973|The Exorcist|BU2eYAO31Cc|0
f|1974|Blazing Saddles|tb2fYUKJdN8|0
f|1974|Young Frankenstein|sO8g8VmFf0M|1
f|1977|Saturday Night Fever|72_L7ZMfJy4|0
f|1978|Grease|THd96gHV7Tg|0
f|1978|Halloween|NT0loXUv-ks|0
f|1978|Superman|pUwxH4SM9Rg|0
f|1980|The Empire Strikes Back|nccmNk8gsOc|0
f|1980|The Shining|FZQvIJxG9Xs|0
f|1981|Raiders of the Lost Ark|0xQSIdSRlAk|0
f|1984|The Karate Kid|XY8amUImEu0|0
f|1985|The Breakfast Club|pfhIcgGpWhs|0
f|1986|Ferris Bueller’s Day Off|0ZDbKhkLxTs|0
f|1987|The Princess Bride|KmXptjknRa8|0
f|1988|Beetlejuice|GuyNP-XyFHs|0
f|1989|The Little Mermaid|ZGZX5-PAwR8|0
f|1991|Beauty and the Beast|-xjqxtt18Ys|0
f|1992|Aladdin|QapaqcDucmg|0
f|1994|The Lion King|lFzVJEksoDY|0
f|1996|Independence Day|kA2WzBi2grE|0
f|1996|Scream|i3J6ACKQ7K0|0
f|1997|Titanic|CHekzSiZjrY|0
f|1998|The Big Lebowski|cd-go0oBF4Y|0
f|1999|The Matrix|tGgCqGm_6Hs|0
f|2000|Gladiator|P5ieIbInFpg|0
f|2001|Harry Potter and the Sorcerer’s Stone|5wUzpKCAD6k|0
f|2004|The Incredibles|ixKqYNMqcnE|0
f|2004|Napoleon Dynamite|ZHDi_AnqwN4|0
f|2007|Superbad|4eaZ_48ZYog|1
f|2008|The Dark Knight|_PZpmTj1Q8Q|0
f|2009|Up|HWEW_qTLSEE|0
f|2009|The Hangover|tlize92ffnY|0
f|2011|Bridesmaids|FNppLrmdyug|0
f|2012|The Avengers|eOrNdBpGMv8|0
f|2014|Interstellar|zSWdZVtXT7E|0
f|2015|Mad Max: Fury Road|hEJnMQG9ev8|0
f|2015|Star Wars: The Force Awakens|sGbxmsDFVnE|0
f|2016|Deadpool|ONHBaC-pfsk|0
f|2017|Get Out|sRfnevzM9kQ|0
f|2019|Parasite|PhPROyE0OaM|0
f|2020|Tenet|LdOM0x0XDMo|0
f|2020|Sonic the Hedgehog|DHR3aHwMe2g|0
f|2021|Spider-Man: No Way Home|rt-2cxAiPJk|0
f|2022|Everything Everywhere All at Once|wxN1T1uxQ2g|0
f|2023|Oppenheimer|bK6ldnjE3Y0|0
f|2024|Inside Out 2|LEjhY15eCx0|0
f|2025|A Minecraft Movie|wJO_vIDZn-I|0
f|2025|Sinners|bKGxHflevuk|0
p|1950|Silly Putty|GxdfoJoWNE4|0
p|1954|Trix cereal|DDF6VccyrNc|0
p|1955|Crest toothpaste|UV3S4BhkhqQ|0
p|1956|Cocoa Puffs|O2Izh2NPDzU|0
p|1957|The Frisbee|rHudFSDKMhs|0
p|1957|Ford Edsel|-ysGpk9ONxw|0
p|1959|Chatty Cathy|Jf3_rQYgEc0|0
p|1960|The Game of Life|GtTDhR4xp-s|0
p|1961|Pampers|Y_Y-LeuEkng|0
p|1963|Mouse Trap, the game|82oepNoBKz0|0
p|1964|G.I. Joe|SaD8WsXbBto|0
p|1964|Pop-Tarts|avQO3iDd8ss|0
p|1964|Rock ’Em Sock ’Em Robots|QTFddaqusKw|0
p|1965|Operation, the game|SGmSnoMltxA|0
p|1965|Polaroid Swinger|Z43tyvpK8us|0
p|1967|Lite-Brite|-ZkyIRzM9TA|0
p|1968|Big Mac (across the US)|_56Ixx02s7o|0
p|1971|Hamburger Helper|Hsx-ftPkAz8|0
p|1972|Magnavox Odyssey|mRYIAYd9CDk|0
p|1972|Polaroid SX-70|eDB9Ty3WPBc|0
p|1973|Shrinky Dinks|a8vKHNupcns|0
p|1974|Connect Four|oUkCPPJ1CNw|0
p|1975|Sony Betamax|ibJC64Z8RHc|0
p|1976|Stretch Armstrong|XTYEslLMZjE|0
p|1977|Apple II|JLXjfhtgtfw|0
p|1978|Speak & Spell|BLMqXiMcAZM|0
p|1981|DeLorean|H9l1Pch1Zs0|0
p|1981|IBM PC|1LR1Xvvch18|0
p|1982|Commodore 64|ZekAbt2o6Ms|0
p|1983|My Little Pony|pnJvkkUgRiw|0
p|1984|Transformers|FIgQ8TKG9zI|0
p|1985|Teddy Ruxpin|8EshrR-xk2E|0
p|1985|Air Jordan|YMnG88vPt2s|0
p|1986|Lazer Tag|uSAPrwWRO4s|0
p|1987|The Legend of Zelda (US)|uI3rO3PbYOo|0
p|1991|Super Nintendo (US)|eSBFw93V3Rg|0
p|1991|Sonic the Hedgehog, the game|mK0OFsWWzu4|0
p|1994|Donkey Kong Country|IM5rYucoQRU|0
p|1995|Nintendo Virtual Boy|MKKK6FH1vGw|0
p|1997|Tamagotchi (US)|YueDmq-w9X8|0
p|1998|iMac|edDmA_OEkpw|0
p|1998|Pokémon Red and Blue (US)|5tTc8__lXkM|0
p|1999|Sega Dreamcast (US)|ZGEL6XWGSy0|0
p|2000|PlayStation 2|C89jht89ln8|0
p|2001|Windows XP|w6lYYjIFvks|0
p|2004|Motorola Razr|N4ezpMXjUjo|0
p|2004|World of Warcraft|vlVSJ0AvZe0|0
p|2005|Xbox 360|GFATqCfmgDM|0
p|2007|Amazon Kindle|FsPF1_tovQw|0
p|2007|Halo 3|3rridXskgWg|0
p|2009|Angry Birds|1Bk_nqUQ0fc|0
p|2010|iPad|uK2KamZ27m4|0
p|2011|Skyrim|JSRtYpNRoN0|0
p|2013|Grand Theft Auto V|hvoD7ehZPcM|0
p|2015|Apple Watch|1f-jqBkqTvk|0
p|2016|AirPods|WpeQMg6YUH0|0
p|2017|Nintendo Switch|OjKRJUmac9U|0
p|2018|Red Dead Redemption 2|F63h3v9QV7w|0
p|2019|Google Stadia|A6Wy_pWscsk|0
p|2020|Animal Crossing: New Horizons|5LAKjL3p6Gw|0
p|2020|Xbox Series X|0tUqIHwHDEc|0
p|2021|Apple AirTag|dJMUYP88lrs|0
p|2021|Windows 11|Uh9643c2P6k|0
p|2022|Steam Deck|AlWgZhMtlWo|0
p|2022|Stray, the cat game|Rda52S3Jah8|0
p|2023|Baldur’s Gate 3|XuCfkgaaa08|0
p|2024|Apple Vision Pro|2yZxhaQgWMI|0
p|2025|Mario Kart World|3pE23YTYEZM|0
e|1951|“I Love Lucy” premieres|mPTo7kbM3Js|0
e|1954|The Chordettes: “Mr. Sandman”|CX45pYvxDiA|0
e|1954|The first four-minute mile|uz3ZLpCmKCM|0
e|1955|“The Mickey Mouse Club” premieres|WjCxmoLR11c|0
e|1956|Johnny Cash: “I Walk the Line”|jh169rVMveA|0
e|1957|Elvis: “Jailhouse Rock”|gj0Rz-uP4Mk|0
e|1957|The BBC’s spaghetti harvest prank|tVo_wkxH9dU|0
e|1958|Chuck Berry: “Johnny B. Goode”|WLMK9-Ns-TY|0
e|1959|“The Twilight Zone” premieres|If3SXJeZzMQ|0
e|1960|Chubby Checker: “The Twist”|im9XuJJXylw|0
e|1961|JFK: “Ask not what your country can do”|mxa4HDgfWFs|0
e|1962|John Glenn orbits the Earth|w_94fAJ5PBo|0
e|1962|Marilyn sings “Happy Birthday, Mr. President”|iH3oOVKt0WI|0
e|1965|The Rolling Stones: “Satisfaction”|ROAKlnaMuRw|0
e|1966|“Star Trek” premieres|hdjL8WXjlGI|0
e|1967|Aretha Franklin: “Respect”|9iayJ8u4Qew|0
e|1969|“Scooby-Doo” premieres|Pgcadrlp6ZA|0
e|1969|The Beatles’ rooftop concert|NCtzkaL2t_Y|0
e|1970|The Jackson 5: “ABC”|ho7796-au8U|0
e|1972|David Bowie: “Starman”|oOKWF3IHu0I|0
e|1973|Secretariat wins the Belmont by 31 lengths|BxA11SJ8vPY|0
e|1974|Nixon resigns|ZEOGJJ7UKFM|0
e|1976|“The Muppet Show” premieres|5zaQgbACc1E|0
e|1977|The Bee Gees: “Stayin’ Alive”|I_izvAbhExY|0
e|1979|The Knack: “My Sharona”|bbr60I0u2Ng|0
e|1979|Sugarhill Gang: “Rapper’s Delight”|mcCK99wHrk0|0
e|1981|The first Space Shuttle launch|KwLlzUSOW_E|0
e|1982|Survivor: “Eye of the Tiger”|btPJPFnesV4|0
e|1983|Michael Jackson’s first moonwalk on TV|CauNjt2j-BM|0
e|1984|Wham!: “Wake Me Up Before You Go-Go”|pIgZ7gMze7A|0
e|1985|A-ha: “Take On Me” (the sketch video)|djV11Xbc914|0
e|1986|Bon Jovi: “Livin’ on a Prayer”|lDK9QqIzhwk|0
e|1988|Bobby McFerrin: “Don’t Worry, Be Happy”|d-diB65scQU|0
e|1989|The Berlin Wall comes down|BpubkTiD6c4|0
e|1990|“The Fresh Prince of Bel-Air” premieres|AVbQo3IOC_A|0
e|1992|Whitney Houston: “I Will Always Love You”|3JWTaaS7LdU|0
e|1993|“Got Milk?” and Aaron Burr|OLSsswr6z9Y|0
e|1994|“Friends” premieres|s2TyVQGoCYo|0
e|1995|Coolio: “Gangsta’s Paradise”|fPO76Jlnz6c|0
e|1997|Hanson: “MMMBop”|NHozn0YXAeE|0
e|1999|Budweiser: “Whassup?”|ikkg4NobV_w|0
e|1999|Backstreet Boys: “I Want It That Way”|4fndeDfaWCg|0
e|2000|*NSYNC: “Bye Bye Bye”|Eo-KmOd3i7s|0
e|2002|Kelly Clarkson wins the first “American Idol”|uC21yoI8Di8|0
e|2003|Outkast: “Hey Ya!”|PWgvGjAhvIw|0
e|2004|Usher: “Yeah!”|GxBSyx85Kp8|0
e|2004|Numa Numa|Cqd1Gvq-RBY|0
e|2006|Shakira: “Hips Don’t Lie”|DUT5rEU6pqM|0
e|2008|Beyoncé: “Single Ladies”|4m1EFMoRFvY|0
e|2008|Obama’s election-night speech|rjW7NYt4cDU|0
e|2011|Nyan Cat|2yJgwwDcgV8|0
e|2011|Volkswagen’s mini Darth Vader ad|6HugFW8rLZ8|0
e|2013|Ylvis: “The Fox (What Does the Fox Say?)”|jofNR_WkoCE|0
e|2014|Taylor Swift: “Shake It Off”|nfWlot6h_JM|0
e|2014|The Ice Bucket Challenge|XS6ysDFTbLU|0
e|2015|Adele: “Hello”|YQHsXMglC9A|0
e|2016|“Pen-Pineapple-Apple-Pen”|0E00Zuayv9Q|0
e|2018|Childish Gambino: “This Is America”|VYOjWnS4cMY|0
e|2019|Billie Eilish: “Bad Guy”|DyDfgMOUjCI|0
e|2020|BTS: “Dynamite”|gdZLi9oWNZg|0
e|2020|“Tiger King”|acTdxsoa428|0
e|2021|Olivia Rodrigo: “Drivers License”|ZmDBbnmKpqQ|0
e|2021|“Squid Game”|oqxAJKy0ii4|0
e|2022|Harry Styles: “As It Was”|H5v3kku4y6Q|0
e|2022|Wednesday’s dance|NakTu_VZxJ0|0
e|2023|King Charles III is crowned|llYB_il1Pw0|0
e|2024|SpaceX catches a rocket booster|XfM-EELBAVk|0
e|2025|Lady Gaga: “Abracadabra”|vBynw9Isr28|0`;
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
yebNIHKAC4A golden-official-lyric-video-kpop-demon-hunters-sony-animation_202511
TVi1NlYBljU SunsetBoulevardTrailer/SunsetBoulevardTrailer.mp4
KLIqErnQCuw AliceInWonderland1951TheatricalTrailer/Alice_In_Wonderland_1951_theatrical_trailer_512kb.mp4
2vm2FdHg7Io RomanHolidayTrailer/RomanHolidayTrailer.mp4
wXRgAXU1-T4 Rebel_Without_a_Cause_trailer/Rebel_Without_a_Cause_trailer.mp4
_jnHydCeYcc forbidden-planet_202111/Forbidden%20Planet.mp4
TEN-2uTi2c0 12AngryMen1957Trailer/12AngryMen1957trailer.mp4
CfsyUyi_FJM videoshop-2026-07-12-20-23-21-289/Videoshop_2026-07-12_20-23-21-289.mp4
ek7T9Gyl_J4 NorthByNorthwestTrailer/NorthByNorthwestTrailer.mp4
x4Nkw59KFBw 101-dalmatians-1961-theatrical-trailer/Animation%20Compendia%20-%20101%20Dalmatians%20-%201961%20Theatrical%20Trailer.mp4
KR7loA_oziY ToKillAMockingbirdTrailer/ToKillaMockingbird1962trailer.mp4
ygyK0HStjwg TheSoundOfMusicTrailer/TheSoundOfMusicTrailer.mp4
2WKPKnggJqk WillyWonkaTheChocolateFactoryTrailer/WillyWonkaTheChocolateFactoryTrailer.mp4
UaVTIH8mujA the-godfather-1972-trailer/The%20Godfather%20(1972)_trailer.mp4
BU2eYAO31Cc exorcist-1973/Exorcist%201973.ia.mp4
sO8g8VmFf0M YoungFrankensteinTrailer/YoungFrankensteinTrailer.mp4
THd96gHV7Tg grease_202109/Grease.ia.mp4
NT0loXUv-ks sinema-trailer_halloween/Halloween%20(1978)%20Trailer%20(480p_30fps_H264-128kbit_AAC).mp4
nccmNk8gsOc empire-strikes-back-trailer/0052667TrailerMov.mp4
KmXptjknRa8 princess-bride-hd-1080p/Princess%20Bride%20HD%201080p.ia.mp4
GuyNP-XyFHs beetlejuice-1988-35mm-trailer/Beetlejuice%201988%2035mm%20trailer.mp4
QapaqcDucmg aladdin-1992-original-theatrical-trailer-ftd-0239/9convert.com%20-%20Aladdin%201992%20original%20theatrical%20trailer%20FTD0239_1080p.ia.mp4
cd-go0oBF4Y officialtrailerthebiglebowskiscenescreen_202002/Official%20Trailer%20%20%20The%20Big%20Lebowski%20%20%20SceneScreen.mp4
tGgCqGm_6Hs the-matrix-1999-720p-trailer/The%20Matrix%201999_720p_trailer.mp4
5wUzpKCAD6k harry-potter-and-the-sorcerers-stone-2001-720p-trailer/Harry%20Potter%20and%20the%20Sorcerers%20Stone_2001_720p_trailer.mp4
4eaZ_48ZYog superbad-trailer-35mm-scans-uhd-prores/FLAT/H.264/Superbad%20(35mm%20Flat%20Trailer%2C%20Cropped%20H264).ia.mp4
zSWdZVtXT7E interstellar-official-trailer-4K-prores/Interstellar_OfficialTrailer_4K_51_prores.mp4
hEJnMQG9ev8 mad-max-fury-road-official-main-trailer-hd/Mad%20Max%EF%BC%9A%20Fury%20Road%20-%20Official%20Main%20Trailer%20%5BHD%5D.mp4
sGbxmsDFVnE starwars-forceawakens-trailer3-prores/Star_Wars-Trailer-3-ProRes1080-5.1-2.0-lpcm.mp4
LdOM0x0XDMo tenet-final-trailer-x-264/TENET%20-%20Final%20Trailer_x264.ia.mp4
DHR3aHwMe2g SonicTheHedgehogTheMovieTrailer/Sonic%20the%20Hedgehog%20The%20Movie%20Trailer.mp4
rt-2cxAiPJk youtube-jWL9AwbirAc/jWL9AwbirAc.mp4
LEjhY15eCx0 inside-out-2-official-trailer-4k/Inside%20Out%202%20Official%20Trailer%20-%204K.mp4
wJO_vIDZn-I youtube-wJO_vIDZn-I/wJO_vIDZn-I.ia.mp4
-ysGpk9ONxw 1957CommercialsForTheEdsel/Edsel1957Ad3.mp4
Z43tyvpK8us polaroid-swinger-commercial-1965/Polaroid%20Swinger%20Commercial%20(1965).mp4
3rridXskgWg sxbx-0515-h-believe-agency-no-slates/SXBX0515H_Believe_Agency_NoSlates.mp4
uK2KamZ27m4 apple-i-pad-is-iconic/Apple%20-%20iPad%20is%20Iconic.mp4
OjKRJUmac9U youtube-f5uik5fgIaI/First_Look_at_Nintendo_Switch-f5uik5fgIaI.mp4
A6Wy_pWscsk google-stadia-launch-trailer/Google%20Stadia%20-%20Official%20Launch%20Trailer%20%5BA6Wy_pWscsk%5D.mp4
dJMUYP88lrs airtag-couch/Couch.mp4
2yZxhaQgWMI youtube-aqTIB_q40bo/aqTIB_q40bo.mp4
3pE23YTYEZM youtube-Ue9MIv_kJMQ/Ue9MIv_kJMQ.mp4
gj0Rz-uP4Mk elvis-presley-jailhouse-rock-stereo-uhd-4-k/Elvis%20Presley%20-%20Jailhouse%20Rock%20(STEREO)%20UHD%204K.ia.mp4
WLMK9-Ns-TY chuck-berry-johnny-b.-goode_202406/Chuck%20Berry%20-%20Johnny%20B.%20Goode%20_%20%D0%A7%D0%B0%D0%BA%20%D0%91%D0%B5%D1%80%D1%80%D0%B8%20-%20%D0%94%D0%B6%D0%BE%D0%BD%D0%BD%D0%B8%20%D0%91%D0%B8%20%D0%93%D1%83%D0%B4.mp4
9iayJ8u4Qew aretha-franklin-respect-1967/Aretha%20Franklin%20-%20Respect%20(1967).mp4
Pgcadrlp6ZA turner_video_393787/393787.mp4
bbr60I0u2Ng rage-hd-knack-my-sharona/%7BRage%20HD%7D%20Knack%20-%20My%20Sharona.mp4
pIgZ7gMze7A youtube-pIgZ7gMze7A/pIgZ7gMze7A.mp4
lDK9QqIzhwk bonjovilivinonaprayer1986/Bon%20Jovi%20-%20Livin'%20on%20a%20Prayer%20(1986).mp4
d-diB65scQU bobby-mcferrin-dont-worry-be-happy_202512/BOBBY%20McFERRIN%20Dont%20Worry%20Be%20Happy.mp4
3JWTaaS7LdU whitney-houston-i-will-always-love-you_202006/Whitney%20Houston-%20I%20Will%20Always%20Love%20You.mp4
fPO76Jlnz6c coolio-gangstas-paradise-feat-l-v-official-music-video1/coolio-gangstas-paradise-feat-l-v-official-music-video(1).mp4
NHozn0YXAeE hanson-mmmbop_202010/HANSON%20-%20MMMBop.mp4
GxBSyx85Kp8 usher-yeah-official-video-ft.-lil-jon-ludacris/Usher%20-%20Yeah!%20(Official%20Video)%20ft.%20Lil%20Jon%2C%20Ludacris.mp4
4m1EFMoRFvY beyonce-single-ladies-put-a-ring-on-it_20260430/Beyonce%20-%20Single%20Ladies%20(Put%20A%20Ring%20On%20It).mp4
2yJgwwDcgV8 nyan-cat/Nyan%20Cat.mp4
nfWlot6h_JM gala.fr-taylor-swift-shake-it-off/Gala.fr%20%E2%80%93%20Taylor%20Swift%20-%20Shake%20It%20Off.mp4
YQHsXMglC9A AdeleHello_20160302_1528/Adele%20-%20Hello.mp4
VYOjWnS4cMY childishgambinothisisamericaofficialvideo_201912/Childish%20Gambino%20-%20This%20Is%20America%20(Official%20Video).mp4
DyDfgMOUjCI billie-eilish-bad-guy-pro-res/Billie%20Eilish%20-%20bad%20guy%20(ProRes).mp4
gdZLi9oWNZg bts-dynamite/BTS%20_%20Dynamite.mp4
ZmDBbnmKpqQ olivia-rodrigo-drivers-license-prores-music-video/OliviaRodrigo_DriversLicense_USUMV2002866_Final_Master_1080p_ProRes.mp4
NakTu_VZxJ0 wednesday-1x-04-wednesday-addams-dance-scene/Wednesday%201x04%20-%20Wednesday%20Addams%20Dance%20Scene.mp4`.split('\n').map(l=>l.split(' ')));
/* Clips that still give the year away in their address or on screen: Elvis, Windows 95. */
const YEARLINK=new Set(['aNYWl13IWhY','lAkuJXGldrM','KLIqErnQCuw','TEN-2uTi2c0','x4Nkw59KFBw','KR7loA_oziY','UaVTIH8mujA','BU2eYAO31Cc','NT0loXUv-ks','GuyNP-XyFHs','QapaqcDucmg','tGgCqGm_6Hs','5wUzpKCAD6k','-ysGpk9ONxw','Z43tyvpK8us','9iayJ8u4Qew','lDK9QqIzhwk']);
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
