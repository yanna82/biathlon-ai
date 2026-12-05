"""Page content for biathlon.ai explainers. House style: answer first, short sentences, no em dashes."""
import json, os

_B = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bodies_batch1.json")))

IBU_RULES = '<a href="https://www.biathlonworld.com/discover-biathlon/how-it-works/rules-overview">IBU rules overview</a>'
IBU_FORMATS = '<a href="https://www.biathlonworld.com/discover-biathlon/how-it-works/competition-formats">IBU competition formats</a>'
IBU_POINTS = '<a href="https://www.biathlonworld.com/discover-biathlon/how-it-works/rankings-points">IBU rankings and points</a>'

PAGES = []

# ---------------- batch 1 ----------------
PAGES.append(dict(
    slug="biathlon-rules",
    title="Biathlon rules for beginners: how a race works | biathlon.ai",
    desc="Biathlon rules explained simply: ski, shoot prone and standing at 50 m, pay for every miss. Race formats, penalties and how to follow a race on TV.",
    h1="Biathlon rules for beginners",
    answer="Biathletes ski a set distance and stop at a shooting range two or four times. Each time they fire five shots at five targets 50 metres away, lying down (prone) or standing. Every miss costs time, usually a 150 metre penalty lap. The fastest total time wins.",
    body=_B["rules_body"],
    cta="Ski hard, then shoot with your pulse in your sights. One free race a day, same wind for everyone.",
    sources=f"{IBU_RULES}, {IBU_FORMATS}",
    related=["race-formats", "penalty-loop", "biathlon-shooting", "biathlon-glossary"]))

PAGES.append(dict(
    slug="penalty-loop",
    title="Biathlon penalty loop explained: 150 m, time cost, rules | biathlon.ai",
    desc="What is the biathlon penalty loop? A 150 m lap skied once for every missed target. How long it takes, which races use it, and how relays and the individual differ.",
    h1="The biathlon penalty loop explained",
    answer="The penalty loop is a 150 metre lap next to the shooting range. In the sprint, pursuit, mass start and relays, a biathlete skis it once for every target they miss, right after shooting. One lap usually costs top athletes around 20 to 30 seconds.",
    body=_B["loop_body"],
    cta="In the biathlon.ai daily race, every miss adds 20 seconds, about the cost of one real penalty loop. Can you shoot clean?",
    sources=f"{IBU_RULES}, {IBU_FORMATS}",
    related=["biathlon-rules", "biathlon-relay", "race-formats", "biathlon-shooting"]))

PAGES.append(dict(
    slug="biathlon-shooting",
    title="Biathlon shooting: distance, target size, prone vs standing | biathlon.ai",
    desc="Biathlon targets are 50 m away. The prone hit zone is 45 mm, the standing target 115 mm. A to-scale diagram, the rifle basics and why shooting is so hard.",
    h1="Biathlon shooting: distance and target size",
    answer="Biathlon targets are always 50 metres away. Lying down (prone), the hit zone is 45 mm wide, a little bigger than a golf ball. Standing, the target is 115 mm wide, a little smaller than a CD. Athletes fire five shots at five targets each time they visit the range.",
    body=_B["shoot_body"],
    cta="In the biathlon.ai daily race, your sight sways with your pulse. Prone is steady but tiny, standing is big but shaky. Just like the real thing.",
    sources=f'{IBU_RULES}, {IBU_FORMATS}, <a href="https://www.nbcolympics.com/news/biathlon-101-rules">NBC Olympics</a>',
    related=["biathlon-rifle", "penalty-loop", "biathlon-rules", "why-biathletes-drool"]))

# ---------------- batch 2 ----------------
PAGES.append(dict(
    slug="race-formats",
    title="Biathlon race formats: why athletes start at different times | biathlon.ai",
    desc="Sprint, pursuit, mass start, individual, relays. Why some biathletes start 30 seconds apart, why the pursuit starts with gaps, and who gets into the mass start.",
    h1="Biathlon race formats: why do they start at different times?",
    answer="It depends on the race. In the sprint and individual, athletes start one by one, 30 seconds apart, and race against the clock. In the pursuit, they start with the time gaps from the sprint, so the first across the line wins. In the mass start and relays, everyone starts together.",
    body="""
<p>You switch on a biathlon race and the leader is in 14th place on the course. Someone else is skiing alone. Nobody seems to be racing anybody. Then the next day, it is a scrum of thirty athletes elbowing out of the stadium. Same sport, very different races. The start is the key.</p>

<h2>Interval starts: sprint and individual</h2>
<p>In the <b>sprint</b> and the <b>individual</b>, athletes leave the start one at a time, 30 seconds apart. It is a time trial. The person in front of you on the course may be well behind on time, so the screen graphic with split times matters more than who you see.</p>
<ul>
<li><b>Sprint:</b> 10 km for men, 7.5 km for women. Two shooting stages: prone, then standing. A 150 metre penalty loop for each miss.</li>
<li><b>Individual:</b> 20 km for men, 15 km for women. Four stages: prone, standing, prone, standing. No loop. Each miss adds one minute.</li>
<li><b>Short individual:</b> 15 km for men, 12.5 km for women. Same shooting, 45 seconds per miss.</li>
</ul>

<h2>Gap starts: the pursuit</h2>
<p>The pursuit follows a sprint. The top 60 from the sprint qualify, and they start in their sprint order with their real time gaps. Win the sprint by 12 seconds and you leave the stadium 12 seconds ahead. From then on it is simple: the first person across the finish line wins.</p>
<p>The pursuit is 12.5 km for men and 10 km for women, with four stages: prone, prone, standing, standing. It is the best race for comebacks. A clean shooter can climb twenty places in an afternoon.</p>

<h2>Everyone at once: the mass start</h2>
<p>In the <b>mass start</b>, 30 athletes start side by side. The field is the top 25 in the World Cup total score plus the best performers from that week's races. It is 15 km for men and 12.5 km for women, shooting prone, prone, standing, standing. First across the line wins.</p>
<p>Only 30 start because the range has to fit everyone at once. Shooting side by side, with rivals finishing around you, is part of the pressure.</p>

<h2>Relays</h2>
<p>Relays start with a mass start too. Each athlete skis a leg with one prone and one standing stage, then tags the next teammate. There are men's, women's, mixed and single mixed relays. More on how they work in <a href="/biathlon-relay/">biathlon relays explained</a>.</p>

<h2>All formats at a glance</h2>
<div class="tbl"><table>
<thead><tr><th>Format</th><th>Start</th><th>Who wins</th></tr></thead>
<tbody>
<tr><td>Sprint</td><td>One by one, 30 s apart</td><td>Fastest time</td></tr>
<tr><td>Individual, short individual</td><td>One by one, 30 s apart</td><td>Fastest time including minute or 45 s penalties</td></tr>
<tr><td>Pursuit</td><td>Gaps from the sprint, top 60</td><td>First across the line</td></tr>
<tr><td>Mass start</td><td>30 athletes together</td><td>First across the line</td></tr>
<tr><td>Relays</td><td>All teams together</td><td>First team across the line</td></tr>
<tr><td>Super sprint</td><td>Qualification, then a final of 30</td><td>First across the line in the final</td></tr>
</tbody></table></div>

<h2>Which race should you watch first?</h2>
<p>The pursuit or the mass start. The person in front is winning, so you can follow it like a running race. Once you know how shooting swings the order, the sprint's clock battle gets exciting too.</p>
""",
    cta="The biathlon.ai daily race is a time trial, like a sprint: ski, prone, ski, standing, ski. Everyone gets the same wind, so you can compare times with friends.",
    sources=f'{IBU_FORMATS}, {IBU_RULES}',
    related=["biathlon-rules", "biathlon-relay", "penalty-loop", "schedule"]))

PAGES.append(dict(
    slug="why-biathletes-drool",
    title="Why do biathletes drool and collapse at the finish? | biathlon.ai",
    desc="Why biathletes drool: the body in the red zone makes more, thicker saliva while athletes breathe through the mouth in cold, dry air. And why they collapse after the line.",
    h1="Why do biathletes drool and collapse at the finish?",
    answer="They drool because extreme effort switches on the body's stress response, which makes the salivary glands produce more and thicker saliva. At the same time athletes breathe through their mouths in cold, dry air. They collapse because cross-country skiing uses almost every muscle at once, and by the line there is nothing left.",
    body="""
<p>The camera zooms in on the leader coming into the range. Long strings of saliva hang from their chin and freeze on their jacket. Ten minutes later, they cross the line and fall flat into the snow. Viewers at home ask the same two questions every winter.</p>

<h2>Why the drool?</h2>
<p>When the body goes into the red zone, the sympathetic nervous system, the "fight or flight" side, goes into overdrive. Researchers explain that this stimulates the salivary glands. They produce more saliva, and it is richer in proteins that make it thick and stringy.</p>
<p>Two more things make it worse. Skiers breathe almost entirely through the mouth to get as much oxygen as possible. And cold air is dry air, so it dries the mouth and concentrates the saliva even more. Swallowing while gasping for breath is hard, so it ends up on the chin.</p>
<p>Some athletes drool far more than others. It depends on genetics, how well hydrated they are, how hard they push and how they breathe. Mostly, it shows how hard someone is pushing.</p>

<h2>Why do they collapse after the line?</h2>
<p>Cross-country skiing is one of the hardest endurance sports there is. Running is mostly legs. Skiing uses legs, arms, shoulders and core all at once, and on the climbs there is no coasting. Studies of skiers have measured work rates above 100 percent of their maximum oxygen uptake on uphill sections. That is more than the body can sustain, so the debt builds.</p>
<p>Biathletes pace the race to empty the tank exactly at the finish. Once they stop pushing, the legs and arms that were holding them up are done. Lying in the snow is simply the easiest position for a body that has nothing left.</p>

<h2>And then they shoot?</h2>
<p>That is the strangest part. In the middle of all this, with a racing pulse and a wet chin, biathletes stop and hit targets the size of a golf ball. They slow their breathing on the last metres into the range and try to fire in the calm moment at the end of a breath. See <a href="/biathlon-shooting/">how small the targets are</a>.</p>
""",
    cta="In the biathlon.ai daily race, skiing hard raises your pulse and makes your sight sway. Rest at the range and you lose time. Find the balance.",
    sources='<a href="https://www.proxcskiing.com/biathlon/why-do-biathletes-drool-so-much/">Pro XC Skiing: Why do biathletes drool so much?</a>, <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7739653">Frontiers in Sports and Active Living (2020)</a>, <a href="https://bjsm.bmj.com/">British Journal of Sports Medicine</a> on mouth breathing in cold air',
    related=["biathlon-shooting", "biathlon-rules", "race-formats", "biathlon-army"]))

PAGES.append(dict(
    slug="biathlon-rifle",
    title="The biathlon rifle: calibre, weight, cost and rules | biathlon.ai",
    desc="Biathletes use a .22 calibre rifle weighing at least 3.5 kg. Trigger rules, magazines, why nearly everyone uses an Anschütz, and what a biathlon rifle costs.",
    h1="The biathlon rifle: calibre, weight and cost",
    answer="A biathlon rifle is a small-bore .22 calibre rifle. Under IBU rules it must weigh at least 3.5 kg without magazines and ammunition, and the trigger needs at least 0.5 kg of pull. Magnifying sights are not allowed. A new top-level rifle costs around CHF 4,000 to 4,600 from Swiss dealers.",
    body="""
<p>Every biathlete skis the whole race with a rifle on their back. Up every climb, down every descent, for up to 20 km. Then they have seconds to swing it off, settle and shoot. The rifle has to be light enough to carry, steady enough to aim and simple enough to work with frozen fingers.</p>

<h2>The basics</h2>
<div class="tbl"><table>
<tbody>
<tr><th>Calibre</th><td>.22 Long Rifle, a small-bore cartridge</td></tr>
<tr><th>Minimum weight</th><td>3.5 kg, without magazines and ammunition</td></tr>
<tr><th>Trigger</th><td>At least 0.5 kg of pull</td></tr>
<tr><th>Sights</th><td>Open aperture sights. No magnifying scopes</td></tr>
<tr><th>Magazines</th><td>Four, with five rounds each</td></tr>
<tr><th>Target distance</th><td>50 metres</td></tr>
</tbody></table></div>
<p>The ammunition is usually subsonic, which is one reason biathletes do not need ear protection on the range.</p>

<h2>Why the minimum weight?</h2>
<p>A lighter rifle would make skiing easier, so the rules set a floor. The 3.5 kg limit dates back to the 1980s, when lighter stock designs arrived and the governing body adopted the new standard. Most competition rifles weigh a little more, around 3.7 to 4 kg.</p>

<h2>Straight-pull action</h2>
<p>Almost all top biathletes use a straight-pull action. Instead of lifting and turning a bolt, the athlete pulls a lever straight back and pushes it forward with thumb and finger. It is fast, and the rifle can stay on the shoulder between shots. The best-known design, the Fortner action, dates from 1984.</p>

<h2>Why does almost everyone use an Anschütz?</h2>
<p>The German maker Anschütz has built biathlon rifles since 1976 and dominates the sport. The company says about 97 percent of biathletes shoot with its rifles. Its current model, the 1827 F, has a harness for carrying, a snow flap on the rear sight and barrels tested in the cold.</p>

<h2>How much does a biathlon rifle cost?</h2>
<p>Swiss dealers list a new Anschütz 1827 F BIONIC at around CHF 4,100 to 4,600. Add a harness, spare magazines, sights and ammunition, and a full set-up costs more. Young athletes often start on club rifles or used ones.</p>

<h2>Small details that matter</h2>
<ul>
<li><b>Arm sling.</b> In prone, athletes clip a sling to a cuff on the upper arm to hold the rifle steady.</li>
<li><b>Spare rounds.</b> In relays, three extra rounds sit in a holder on the stock and are loaded by hand.</li>
<li><b>Carrying harness.</b> Straps hold the rifle flat on the back so it does not bounce while skiing.</li>
</ul>
""",
    cta="No rifle needed for the biathlon.ai daily race. Just a steady thumb and good timing.",
    sources=f'{IBU_RULES}, <a href="https://www.outdoorlife.com/guns/anschutz-1827-f/">Outdoor Life</a>, <a href="https://www.anschuetz-sport.com/en/biathlon/">Anschütz</a>, <a href="https://en.wikipedia.org/wiki/Ansch%C3%BCtz_1827_Fortner">Wikipedia: Anschütz 1827 Fortner</a>, Swiss dealer listings (Birkenast, Indoor Swiss)',
    related=["biathlon-shooting", "biathlon-relay", "biathlon-bibs", "biathlon-army"]))

PAGES.append(dict(
    slug="biathlon-relay",
    title="Biathlon relays explained: spare rounds, tags, mixed relays | biathlon.ai",
    desc="How biathlon relays work: four legs, one prone and one standing stage each, three hand-loaded spare rounds, then penalty loops. Plus the mixed and single mixed relay.",
    h1="Biathlon relays explained",
    answer="In a biathlon relay, teams of four start together. Each athlete skis three loops, shooting prone after the first and standing after the second, then tags a teammate. At each stage they get three spare rounds, loaded by hand, before any penalty loop. The first team across the line wins.",
    body="""
<p>Relays are where biathletes look most human. You see them fumbling single bullets out of a holder with numb fingers while rivals ski away. Or hitting the last target with the last spare round and punching the air. Here is what is going on.</p>

<h2>How a leg works</h2>
<ol>
<li>The first athletes from every team start together in a mass start.</li>
<li>They ski a loop, then shoot five shots prone.</li>
<li>They ski a second loop, then shoot five shots standing.</li>
<li>They ski a final loop and tag the next teammate in the handover zone. A touch is enough.</li>
</ol>
<p>Men ski 4 × 7.5 km, with three 2.5 km loops per leg. Women ski 4 × 6 km, with three 2 km loops per leg.</p>

<h2>Spare rounds: eight bullets for five targets</h2>
<p>Here is the twist. In relays, each athlete has three extra rounds per shooting stage. The first five come from the magazine as usual. The spares sit in a holder on the rifle or are placed on the mat, and must be loaded one at a time by hand. That is slow, especially with cold fingers, so a spare costs seconds even when it hits.</p>
<p>Only if targets are still standing after all eight shots does the athlete ski the 150 metre <a href="/penalty-loop/">penalty loop</a>, once per target. A penalty loop in a relay is a disaster for the team.</p>

<h2>Who skis which leg?</h2>
<p>Each leg wears its own bib colour, so you can see at a glance where each team is. At Ruhpolding, for example, the first leg wears red, the second green and the third yellow.</p>

<h2>Mixed relay</h2>
<p>Two women and two men per team, each skiing 6 km with one prone and one standing stage. Same spare round and penalty loop rules as the other relays.</p>

<h2>Single mixed relay</h2>
<p>The shortest, fastest team race. One woman and one man alternate over four legs, so each skis twice. Every leg is two loops with a prone stage after the first and a standing stage after the second. The penalty loop is shorter here: 75 metres. In total, the woman skis 6 km and the man 7.5 km, or the other way round depending on who starts.</p>

<h2>Why fans love relays</h2>
<p>Everyone starts together, so the leader is the leader. The order can flip at every visit to the range. And with a whole team's race riding on it, the final standing stage is often the most tense moment.</p>
""",
    cta="Your biathlon.ai race is a solo effort, but the daily wind is the same for everyone. Challenge three friends and call it a relay.",
    sources=f'{IBU_FORMATS}, {IBU_RULES}, <a href="https://www.biathlon-ruhpolding.de/en/node/118">Biathlon Ruhpolding</a>',
    related=["race-formats", "penalty-loop", "biathlon-bibs", "biathlon-rules"]))

PAGES.append(dict(
    slug="biathlon-army",
    title="Why are so many biathletes in the army or police? | biathlon.ai",
    desc="Biathlon grew out of Scandinavian military training. Today many biathletes in France, Germany and Italy are soldiers, police or customs officers. Here is why.",
    h1="Why are so many biathletes soldiers?",
    answer="Biathlon grew out of Scandinavian military ski training. Today, armies, police forces and customs services in countries like France, Germany, Italy and Switzerland employ top athletes so they can train full time with a salary and a job after their career. Norway and Sweden are exceptions: their biathletes are mostly civilians.",
    body="""
<p>Watch the podium at a French World Cup and the commentator may call the winner "sergeant". It is not a nickname. Many of the world's best biathletes hold real ranks in the army or police. It is one of the sport's oddest quirks, and it makes sense once you know the history and the money.</p>

<h2>Where biathlon came from</h2>
<p>Skiing with a rifle was a military skill long before it was a sport. Soldiers in Scandinavia trained to move fast over snow and shoot on arrival. An early team version called military patrol appeared at the first Winter Olympics. Biathlon as we know it joined the Olympic programme in 1960.</p>

<h2>Why the link is still strong</h2>
<p>Biathlon pays very little outside the very top. Without support, families would pay for years of training. So several countries use public employers to fund elite sport. Athletes get a salary, time to train, coaching and a guaranteed career once they stop racing.</p>
<ul>
<li><b>France:</b> Olympic champions Lou Jeanmonnot and Éric Perrot both hold the rank of sergeant in the French Army.</li>
<li><b>Germany:</b> young biathletes train twice a day and spend the time in between learning to be soldiers or officers at bases near Ruhpolding and Oberhof. Others join the police or customs. Philipp Nawrath is a police sergeant in Bavaria.</li>
<li><b>Italy:</b> top athletes join military sports groups. Lisa Vittozzi, Olympic pursuit champion in 2026, is a member of the army's sports centre.</li>
<li><b>Switzerland and Poland:</b> biathletes often work for customs, defence or the police.</li>
<li><b>United States:</b> the Army's World Class Athlete Program and the National Guard support several biathletes.</li>
</ul>

<h2>The exceptions</h2>
<p>Norway and Sweden, two of the strongest biathlon nations, do it differently. Their athletes are mostly civilians, and Norway's head coach has said the country has no programme preparing biathletes for military service. In Finland, some biathletes work in the military, but it is neither required nor common.</p>

<h2>Is it really a military sport today?</h2>
<p>Not really. As Science Norway put it, biathletes are not primarily seen as a military resource. The army, police and customs are mostly a way to organise and pay for elite sport. The rifle is a .22 target rifle, not a weapon of war.</p>
""",
    cta="No uniform required. Ski, shoot and post your time in today's biathlon.ai race.",
    sources='<a href="https://www.ksl.com/article/51450589/biathlons-military-legacy-lives-on-as-olympic-athletes-combine-sport-and-service">Associated Press, February 2026</a>, <a href="https://www.sciencenorway.no/cross-country-skiing-history-sports/cross-country-skiing-and-rifle-shooting-biathlon-is-norways-secret-martial-art/1877230">Science Norway</a>, <a href="https://www.skiinghistory.org/tags/military">Skiing History</a>, <a href="https://www.nbcolympics.com/post/318046">NBC Olympics</a>',
    related=["biathlon-rifle", "biathlon-rules", "why-biathletes-drool", "biathlon-glossary"]))

PAGES.append(dict(
    slug="biathlon-bibs",
    title="Biathlon bib colours explained: yellow, red, blue, silver | biathlon.ai",
    desc="What the yellow, red, blue and silver bibs mean in biathlon, why relay athletes wear different colours, and what the band on a biathlete's upper arm is for.",
    h1="Biathlon bib colours and armbands explained",
    answer="In the World Cup, the yellow bib marks the overall leader, the red bib the leader of that race's discipline, and the blue bib the best young athlete (under 23). Since the 2025/26 season, a silver bib marks the best athlete aged 33 or older. The band on the upper arm holds the rifle sling for prone shooting.",
    body=f"""
<p>Most biathletes race in a plain white or numbered bib. A few stand out in yellow, red, blue or silver. Those colours are earned, and they tell you who is leading what before the race even starts.</p>

<h2>The leader bibs</h2>
<div class="tbl"><table>
<thead><tr><th>Bib</th><th>Who wears it</th><th>Bonus per race</th></tr></thead>
<tbody>
<tr><td><b>Yellow</b></td><td>Leader of the World Cup total score</td><td>€1,400</td></tr>
<tr><td><b>Red</b></td><td>Leader of the discipline being raced, for example the sprint standings in a sprint</td><td>€1,100</td></tr>
<tr><td><b>Blue</b></td><td>Best athlete under 23 in the total score</td><td>€600</td></tr>
<tr><td><b>Silver</b></td><td>Best athlete aged 33 or older in the total score, new from 2025/26</td><td>Not stated</td></tr>
</tbody></table></div>
<p>The IBU pays a bonus every time an athlete races in a yellow, red or blue leader bib.</p>
<p>At the end of the season, the overall winner takes the Big Crystal Globe. Each discipline winner gets a Small Crystal Globe.</p>

<h2>Relay colours</h2>
<p>In relays, each leg has its own bib colour, so you can tell at a glance which leg a team is on. At Ruhpolding, for example, the first leg wears red, the second green and the third yellow.</p>

<h2>What is the band on the upper arm?</h2>
<p>That is the sling cuff. For prone shooting, the rifle sling clips to a cuff around the upper arm. With arm, sling and rifle locked together, the strap takes much of the weight off the muscles, which makes the rifle steadier. Athletes clip in as they lie down and unclip before they stand up. In standing shooting they do not use it.</p>

<h2>And the numbers?</h2>
<p>Start numbers follow the format. In the pursuit, the start order comes straight from the sprint result, so a low number means a good sprint. In the sprint and individual, start groups are drawn. At the Olympics, for example, the top-ranked athletes get some choice of group.</p>
""",
    cta="Earn your own bragging rights. One race a day on biathlon.ai, same wind for everyone.",
    sources=f'{IBU_POINTS}, <a href="https://biathlonworld.com/news/detail/nove-mesto-single-mixed">IBU news: Silver Bib</a>, <a href="https://www.biathlon-ruhpolding.de/en/node/118">Biathlon Ruhpolding</a>, <a href="https://www.si.com/olympics/2018/02/13/biathlon-gun-rifle-caliber">Sports Illustrated</a>, <a href="https://en.wikipedia.org/wiki/Biathlon_World_Cup">Wikipedia: Biathlon World Cup</a>',
    related=["biathlon-relay", "biathlon-rifle", "race-formats", "biathlon-glossary"]))

PAGES.append(dict(
    slug="biathlon-games-for-kids",
    title="Biathlon games for kids: easy PE and party ideas | biathlon.ai",
    desc="Biathlon games for kids and school PE, no rifles needed. Run, throw beanbags at targets, ski a penalty lap for every miss. Five ideas with setup, rules and variations.",
    h1="Biathlon games for kids and school PE",
    answer="Swap the rifle for beanbags or soft balls. Children run a lap, throw five beanbags at targets, and run a short penalty lap for every miss. Add a lying-down round with a small target and a standing round with a big one, just like real biathlon. No skis or snow needed.",
    body="""
<p>Biathlon is perfect for a PE lesson. It mixes running with a calm, precise skill, and kids quickly discover that a pounding heart makes aiming harder. You need cones, a few hoops or buckets, and beanbags or soft balls. Nothing that looks like a weapon.</p>

<h2>1. Classic beanbag biathlon</h2>
<p><b>Setup:</b> mark a running loop of 100 to 200 metres with cones. At one side, set a throwing line and five targets: hoops on the ground or buckets, 3 to 5 metres away. Mark a small penalty loop nearby.</p>
<p><b>Rules:</b> run one loop, throw five beanbags, run one penalty loop for each miss, then run the finishing loop. Fastest time wins.</p>

<h2>2. Prone and standing</h2>
<p>Make it closer to the real thing. In the first throwing round, children lie on their tummy and throw at a small target, like a bucket. In the second round, they stand and throw at a bigger target, like a hoop. Ask them which felt easier and why. Real biathletes have a tiny target lying down and a bigger one standing.</p>

<h2>3. Heartbeat challenge</h2>
<p>A great science link. Each child throws five beanbags calmly and counts hits. Then they do 30 seconds of star jumps and throw again straight away. Fewer hits? That is the biathlon problem. Ask them to try breathing out slowly before each throw and see if it helps.</p>

<h2>4. Pursuit start</h2>
<p>After a first race, start a second race with gaps. The winner of the first race starts first, the second starts a few seconds later, and so on. Now the first child across the line wins. Clean throwers can catch up fast.</p>

<h2>5. Team relay</h2>
<p>Teams of three or four. Each child runs a loop and throws, then tags the next teammate. Give each thrower three spare beanbags that must be picked up from a box one at a time, like hand-loaded spare rounds. Penalty laps only for targets still empty after all eight throws.</p>

<h2>Tips for teachers and parents</h2>
<ul>
<li>Keep loops short for younger children so the throwing matters as much as the running.</li>
<li>Use a stopwatch and a whistle for the start. Children love official timing.</li>
<li>Indoors, use paper balls and bins, and laps around the gym.</li>
<li>In snow, do the loops on snowshoes or cross-country skis if you have them.</li>
<li>Explain the real rules first with our <a href="/biathlon-rules/">biathlon rules for beginners</a>.</li>
</ul>
""",
    cta="Back in the classroom? Put today's biathlon.ai race on the board and let the class take turns. Ski with Left and Right, then shoot.",
    sources=f'{IBU_RULES} for the real rules the games are based on',
    related=["biathlon-rules", "race-formats", "biathlon-relay", "penalty-loop"]))

PAGES.append(dict(
    slug="biathlon-glossary",
    title="Biathlon glossary: terms explained from A to Z | biathlon.ai",
    desc="Biathlon terms explained: clean, prone, standing, penalty loop, spare rounds, zeroing, pursuit, mass start, yellow bib, crystal globe and more. A plain-English glossary.",
    h1="Biathlon glossary",
    answer="Biathlon has its own language. The essentials: prone (P) and standing (S) are the two shooting positions, a clean stage means five hits from five shots, the penalty loop is the 150 metre lap for each miss, and the yellow bib marks the World Cup leader.",
    body="""
<p>Commentators speed through a lot of jargon. Here is what the words mean, in plain English.</p>
<dl>
<dt>Biathlon</dt><dd>Cross-country skiing combined with rifle shooting. From Greek "bi", two, and "athlon", contest.</dd>
<dt>Bout or stage</dt><dd>One visit to the shooting range: five shots at five targets.</dd>
<dt>Clean</dt><dd>All five targets hit in a stage, or no misses in the whole race. "She shot clean" is high praise.</dd>
<dt>Crystal globe</dt><dd>The season trophies. The Big Crystal Globe goes to the overall World Cup winner, Small Crystal Globes to the winners of each discipline.</dd>
<dt>Handover zone</dt><dd>The area where relay athletes tag the next teammate. A touch is enough.</dd>
<dt>Individual</dt><dd>The longest race: 20 km for men, 15 km for women, four stages, one minute added per miss.</dd>
<dt>Lane</dt><dd>One of the 30 shooting positions on the range, each with its own five targets.</dd>
<dt>Mass start</dt><dd>A race where 30 athletes start together. First across the line wins.</dd>
<dt>Mixed relay</dt><dd>A relay with two women and two men per team.</dd>
<dt>P and S</dt><dd>Shorthand for prone and standing. "PPSS" means two prone stages, then two standing.</dd>
<dt>Penalty loop</dt><dd>A 150 metre lap skied once for each missed target. See <a href="/penalty-loop/">the penalty loop explained</a>.</dd>
<dt>Prone</dt><dd>Shooting while lying on the stomach. Steadier, so the hit zone is only 45 mm wide.</dd>
<dt>Pursuit</dt><dd>A race where athletes start with their time gaps from the sprint. First across the line wins.</dd>
<dt>Range</dt><dd>The shooting area in the stadium, with targets 50 metres away.</dd>
<dt>Red bib</dt><dd>Worn by the leader of the discipline being raced.</dd>
<dt>Relay</dt><dd>Teams of four, each skiing one leg with a prone and a standing stage.</dd>
<dt>Short individual</dt><dd>A shorter individual: 15 km for men, 12.5 km for women, 45 seconds per miss.</dd>
<dt>Single mixed relay</dt><dd>One woman and one man alternating over four short legs, with a 75 metre penalty loop.</dd>
<dt>Skating</dt><dd>The fast, V-shaped skiing style almost all biathletes use. All techniques are allowed.</dd>
<dt>Sling</dt><dd>The strap that links the rifle to a cuff on the upper arm for prone shooting.</dd>
<dt>Spare rounds</dt><dd>In relays, three extra bullets per stage, loaded by hand, before any penalty loop.</dd>
<dt>Sprint</dt><dd>10 km for men, 7.5 km for women, one prone and one standing stage, 30 second interval starts.</dd>
<dt>Standing</dt><dd>Shooting upright with no support. Shakier, so the target is 115 mm wide.</dd>
<dt>Super sprint</dt><dd>A short format with a qualification round and a mass-start final for the top 30.</dd>
<dt>Total score</dt><dd>The overall World Cup ranking across all individual races.</dd>
<dt>Yellow bib</dt><dd>Worn by the overall World Cup leader. See <a href="/biathlon-bibs/">bib colours explained</a>.</dd>
<dt>Zeroing</dt><dd>Practice shots before the race to adjust the sights for the day's wind and light.</dd>
</dl>
""",
    cta="Now you speak biathlon. Go shoot clean in today's biathlon.ai race.",
    sources=f'{IBU_RULES}, {IBU_FORMATS}, {IBU_POINTS}',
    related=["biathlon-rules", "race-formats", "biathlon-bibs", "penalty-loop"]))

PAGES.append(dict(
    slug="le-grand-bornand",
    title="Biathlon Le Grand-Bornand 2026: schedule, times, tickets | biathlon.ai",
    desc="Biathlon World Cup Le Grand-Bornand, 10 to 13 December 2026: sprints, pursuits and mass starts at the Sylvie-Becaert stadium. Race times, tickets and what to watch.",
    h1="Biathlon World Cup Le Grand-Bornand 2026",
    answer="The World Cup comes to Le Grand-Bornand in the Aravis mountains, Haute-Savoie, France, from 10 to 13 December 2026. Racing is at the Sylvie-Becaert stadium: sprints on Thursday and Friday, pursuits on Saturday and mass starts on Sunday.",
    checked="5 December 2026",
    body="""
<p>Le Grand-Bornand is France's home race on the World Cup circuit, held in a village stadium in the Aravis mountains. Expect strong support for the French team. In 2026 the stop comes a week earlier than usual.</p>

<h2>Race schedule</h2>
<div class="tbl"><table>
<thead><tr><th>Day</th><th>Time (CET)</th><th>Race</th></tr></thead>
<tbody>
<tr><td>Thursday 10 December</td><td>14:15</td><td>Women's 7.5 km sprint</td></tr>
<tr><td>Friday 11 December</td><td>14:15</td><td>Men's 10 km sprint</td></tr>
<tr><td>Saturday 12 December</td><td>12:15</td><td>Women's 10 km pursuit</td></tr>
<tr><td>Saturday 12 December</td><td>14:45</td><td>Men's 12.5 km pursuit</td></tr>
<tr><td>Sunday 13 December</td><td>12:15</td><td>Women's 12.5 km mass start</td></tr>
<tr><td>Sunday 13 December</td><td>14:45</td><td>Men's 15 km mass start</td></tr>
</tbody></table></div>
<p>Times are from the organisers' published programme. Check the IBU site on race day in case of changes.</p>

<h2>Why this weekend is worth watching</h2>
<ul>
<li><b>The classic trio.</b> Sprint, then pursuit, then mass start. The sprint sets the pursuit start order, so Thursday and Friday shape Saturday. New to the formats? Read <a href="/race-formats/">why biathletes start at different times</a>.</li>
<li><b>Tight racing.</b> Last season's men's sprint here was called the closest in biathlon history, with the top six within nine seconds.</li>
<li><b>Home team.</b> France is one of the strongest biathlon nations, so the home athletes are often in the fight.</li>
</ul>

<h2>Going in person</h2>
<p>Tickets went on sale on 5 October. A four-day trackside pass starts at €98, and a grandstand pass at €220. The event week runs from 7 December with training, and racing runs from Thursday 10 to Sunday 13 December. Tickets are sold online and at the Le Grand-Bornand tourist office.</p>

<h2>What comes next</h2>
<p>After Le Grand-Bornand, the World Cup breaks for Christmas and returns in Pokljuka, Slovenia, on 2 January. See the full <a href="/schedule/">2026/27 race schedule</a>.</p>
""",
    cta="Racing in the Aravis this weekend. Between races, take on today's biathlon.ai challenge and compare your time with friends.",
    sources='<a href="https://www.nordicmag.info/en/biathlon-the-official-programme-for-the-2026-grand-bornand-world-cup-1123/">Nordic Magazine: official programme</a>, <a href="https://www.tourisme-haute-savoie.com/en/news-from-haute-savoie/activities-events/biathlon-in-le-grand-bornand-tickets-for-the-2026-world-cup-are-now-on-sale/">Haute-Savoie tourism: tickets</a>, <a href="https://en.wikipedia.org/wiki/2025%E2%80%9326_Biathlon_World_Cup">Wikipedia: 2025–26 Biathlon World Cup</a>',
    related=["race-formats", "biathlon-rules", "penalty-loop", "biathlon-bibs"]))
