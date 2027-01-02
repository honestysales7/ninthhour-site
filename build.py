"""Builds the ninthhour.org static site: index.html, privacy/index.html, terms/index.html."""
import pathlib

ROOT = pathlib.Path(__file__).parent
LEGAL = pathlib.Path('/home/claude/ninth-hour/legal')
PLAY = 'https://play.google.com/store/apps/details?id=org.ninthhour.app'
APPSTORE = 'https://apps.apple.com/app/id6839584853'

CSS = """
:root{--bg:#0B1026;--gold:#F5C451;--peach:#FFB38A;--rose:#B3577A;--violet:#2A1E5C;--text:#F4EFE6;--muted:#C9C3D9;--card:rgba(255,255,255,.06);--line:rgba(255,255,255,.12)}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
a{color:var(--gold)}
.wrap{max-width:1080px;margin:0 auto;padding:0 22px}
header.nav{position:sticky;top:0;z-index:5;background:rgba(11,16,38,.82);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
header.nav .wrap{display:flex;align-items:center;justify-content:space-between;height:62px}
.brand{display:flex;align-items:center;gap:10px;color:var(--text);text-decoration:none;font:600 20px Georgia,serif}
.brand img{width:34px;height:34px;border-radius:9px}
.nav a.link{color:var(--muted);text-decoration:none;margin-left:18px;font-size:15px}
.hero{background:linear-gradient(160deg,#0B1026 0%,#2A1E5C 45%,#B3577A 82%,#FFB38A 100%);padding:70px 0 80px;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}
h1{overflow-wrap:break-word;font:700 clamp(40px,7vw,68px)/1.05 Georgia,serif;margin:0 0 14px}
.tag{color:var(--gold);font-weight:600;font-size:20px;margin:0 0 14px}
.lead{color:#F6F1FA;font-size:22px;max-width:520px}
.btn{display:inline-flex;align-items:center;gap:10px;background:linear-gradient(135deg,#F5C451,#FFB38A);color:#1A1430;font-weight:700;padding:14px 24px;border-radius:999px;text-decoration:none;box-shadow:0 10px 30px rgba(245,196,81,.35);margin-top:18px}
.small{color:var(--muted);font-size:17px;margin-top:10px}
.phone{justify-self:center;width:300px;border-radius:34px;border:8px solid #141a38;box-shadow:0 30px 70px rgba(0,0,0,.5)}
section{padding:70px 0}
h2{font:700 34px/1.2 Georgia,serif;margin:0 0 10px}
.sub{color:var(--muted);margin:0 0 34px;max-width:640px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.news{display:grid;gap:14px;max-width:760px}.news h3{margin:0 0 6px}.when{font-size:14px;font-weight:600;opacity:.6;margin-left:8px}
.card{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:24px}
.card .i{font-size:30px}.card h3{margin:8px 0 6px;font-size:19px}.card p{margin:0;color:var(--muted);font-size:19px}
.shots{display:flex;gap:18px;overflow-x:auto;padding-bottom:12px;scroll-snap-type:x mandatory}
.shots img{width:220px;flex:none;border-radius:22px;scroll-snap-align:start;border:1px solid var(--line)}
.hours{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.hour{border-radius:18px;padding:18px;background:var(--card);border:1px solid var(--line)}
.hour b{display:block;color:var(--gold);font-size:18px}.hour span{color:var(--muted);font-size:17px}
.verse{text-align:center;font:italic 24px/1.5 Georgia,serif;max-width:760px;margin:0 auto}
.verse small{display:block;font:15px system-ui;color:var(--gold);margin-top:10px;font-style:normal}
.price{display:grid;grid-template-columns:1fr 1fr;gap:18px;max-width:720px}
.price .card b{font-size:30px;color:var(--gold)}
footer{border-top:1px solid var(--line);padding:34px 0;color:var(--muted);font-size:17px}
footer a{color:var(--muted);margin-right:16px;overflow-wrap:anywhere}.phone{max-width:100%;height:auto}.legal a{overflow-wrap:anywhere}
.legal{max-width:760px;padding:50px 22px 70px;margin:0 auto}.legal h1{font-size:42px}.legal h2{font-size:24px;margin-top:30px}
.legal p,.legal li{color:#F1ECF7;font-size:20px;line-height:1.6}
@media(max-width:820px){.hero .wrap{grid-template-columns:1fr;text-align:center}.lead{margin:0 auto}.grid{grid-template-columns:1fr}.hours{grid-template-columns:1fr 1fr}.price{grid-template-columns:1fr}.nav a.link{display:none}}
"""


TRUMPET = '<button id="snd" aria-label="Turn welcome trumpet off" title="Welcome trumpet" style="position:fixed;right:14px;bottom:14px;z-index:50;width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.25);background:rgba(11,16,38,.85);color:#E9C46A;font-size:20px;cursor:pointer">&#128264;</button>\n<audio id="trumpet" src="/sound/welcome-trumpet.mp3" preload="auto"></audio>\n<script>(function(){var a=document.getElementById(\'trumpet\'),b=document.getElementById(\'snd\'),off=false,done=false;\ntry{off=localStorage.getItem(\'nh-trumpet\')===\'off\'}catch(e){}\nfunction show(){b.innerHTML=off?\'&#128263;\':\'&#128264;\';b.setAttribute(\'aria-label\',off?\'Turn welcome trumpet on\':\'Turn welcome trumpet off\')}\nfunction play(){if(off||done)return;a.volume=0.8;var p=a.play();if(p&&p.then)p.then(function(){done=true;stop()}).catch(function(){});}\nvar ev=[\'pointerdown\',\'keydown\',\'touchstart\',\'scroll\'];function first(){play()}\nfunction stop(){ev.forEach(function(e){removeEventListener(e,first,true)})}\nev.forEach(function(e){addEventListener(e,first,{capture:true,passive:true})});\nb.addEventListener(\'click\',function(ev2){ev2.stopPropagation();off=!off;try{localStorage.setItem(\'nh-trumpet\',off?\'off\':\'on\')}catch(e){};show();if(off){a.pause();a.currentTime=0}else{done=false;play()}});\nshow();play();})();</script>\n'

def page(title, desc, body, depth=0):
    trumpet = TRUMPET if depth == 0 else ""
    up = '../' * depth
    return f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><script src="/reader.js"></script>
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="https://ninthhour.org/img/og.jpg"><meta property="og:type" content="website">
<meta name="theme-color" content="#0B1026">
<link rel="icon" href="{up}favicon.png">
<style>{CSS}</style></head><body>
<header class="nav"><div class="wrap"><a class="brand" href="{up or './'}"><img src="{up}img/icon.png" alt="">Ninth Hour</a>
<nav><a class="link" href="{up}#features">Features</a><a class="link" href="{up}messages/">Messages</a><a class="link" href="{up}#new">What&rsquo;s new</a><a class="link" href="{up}#free">Free</a><a class="link" href="{up}#watch">Watch</a><a class="link" href="mailto:hello@ninthhour.org">Contact</a></nav></div></header>
{body}
<footer><div class="wrap"><a href="https://www.youtube.com/@ninthhourapp">▶ YouTube</a><a href="https://www.tiktok.com/@ninthhourapp">♪ TikTok</a><a href="{up}privacy/">Privacy</a><a href="{up}terms/">Terms</a><a href="mailto:hello@ninthhour.org">hello@ninthhour.org</a>
<p>&copy; 2026 Honesty Sales Ltd &middot; Company no. 15075596 &middot; PA103 Technology Centre, Glaisher Drive, Wolverhampton WV10 9RU, UK</p></div></footer>
{trumpet}</body></html>"""


FEATURES = [
    ('🔔', 'Calls to prayer', 'Gentle calls at the ancient hours, from dawn to night, with natural sounds like bells and cockcrow.'),
    ('🙏', 'Guided prayer', 'Short guided sessions that walk you through praise, confession, thanks and asking.'),
    ('📖', 'The Word every day', 'A Psalm, a Proverb and a Gospel chapter each day, plus a daily verse to share.'),
    ('🪔', 'Keep your lamp burning', 'Four days a week keeps your lamp burning, with a calendar of every day you prayed and read. A missed day never puts it out.'),
    ('✍️', 'Reflect', 'A daily question and a private journal kept only on your phone.'),
    ('🌅', 'Follows the sun', 'Prayer times move with sunrise and sunset where you live.'),
    ('🔊', 'Listen to the Word', 'Hear each chapter read aloud by a professional Bible narrator, slower or faster.'),
    ('🖍️', 'Colour and share verses', 'Tap verses to colour them, copy them, or share them as text or a beautiful picture.'),
    ('📱', 'Any screen', 'Works upright or sideways, on phones and tablets.'),
    ('📝', 'Prayer list', 'Write down what you are praying for. Your requests come round in your times of prayer, and you can look back on the prayers God has answered.'),
    ('⏰', 'A pattern for every hour', 'Mornings to offer the day, the Lord’s Prayer line by line at midday, and a quiet look back over the day at night.'),
    ('📜', 'The whole Bible', 'All 66 books with section headings, the words of Jesus in red, notes, saved verses, related verses and search.'),
    ('🎧', 'Listen anywhere', 'Start the reading from any verse, and pause or carry on from your lock screen or headphones.'),
    ('👓', 'Easy reading', 'Bigger and bolder words, clearer letters, strong contrast, a light Bible page and a verse that fills the whole screen. Made for older readers and anyone who finds it hard to see.'),
    ('🌏', 'The Bible in 34 more languages', 'Read the whole Bible in Spanish, Hindi, Chinese, Russian, Urdu, Tamil, Hausa, Tagalog and many more, and let your phone read it aloud if it has a voice for that language.'),
    ('💛', 'How are you today?', 'Worried, lonely, grieving, tempted, thankful or awake at night: tap how you are, and find words from the Bible, a short prayer and where to turn next.'),
    ('🌅', 'Start here', 'New to the Bible, or coming back? Seven days, five minutes each.'),
    ('🕊️', 'The forgiveness walk', 'Seven gentle days with God and a hurt you still carry. Your words stay on your phone.'),
    ('💗', 'Learn by heart', 'Verses whose words fade as you learn them, then come back days later to be said again.'),
    ('🌙', 'Bedtime', 'A quiet psalm to end the day, with a timer that stops the reading while you fall asleep.'),
    ('🤲', 'One kind thing', 'Every day, one small act of love for somebody near you.'),
    ('🌍', 'Eight languages', 'Use the app and read the Bible in English, Asante Twi, French, German, Portuguese, Swahili, Arabic or Hebrew.'),
]

# Newest first. Add a line here with every app update.
# Only the newest (first) entry is shown on the site; older ones are kept here as a record.
RELEASES = [
    ('0.12.0', 'January 2027', 'New: <b>Together</b>. Each day we all pray for the same thing at the ninth hour, each of us where we are. Together is now at the bottom of the app, with the prayer of the day and its verse, your prayer circles, asking for prayer, and testimonies. Your prayer plans have moved: open them from Settings, or from Today. In prayer circles you can now report a prayer that should not be there, or hide a person. It is ready now on <a href="/app/together">the web version</a>, and comes to phones as a small free update.'),
    ('0.12.0', 'December 2026', 'New: <b>share it with your family</b>. Everything under For the family now has a Share button: The Bible Story, Kids, Teens, Grown-ups, Sunday school and Songs. Send a story, a lesson or a song to somebody you love, and it opens straight away for them, with or without the app, in any of our eight languages. <a href="/family/kids/noah/">See one: Noah and the Big Boat</a>. It arrives as a small free update: open Ninth Hour on Wi-Fi for a few minutes, then close and reopen it. It is ready now on <a href="/app/">the web version</a>.'),
    ('0.12.0', 'December 2026', 'New: <b>a how-to for every day</b>. Each day the Today screen shows one small thing to try, from falling asleep with a psalm to praying with family far away. Three short steps, a verse, and a button that takes you there, with the steps staying beside you while you try. Open <a href="/app/howto">all the how-tos</a> whenever you like, in all eight languages. Also new: small steps for every day (<b>How are you today?</b>, <b>Start here</b>, the forgiveness walk, Learn by heart, Bedtime), Easy reading, listening to chosen verses, the Bible in 34 more languages, and <b>Before social media</b>, a guide for iPhone. <b>Words you can read</b>: Ninth Hour now asks if the words are easy to read when you first open it, with four sizes to choose from, and in the Bible you can stretch the words bigger with two fingers. It is all ready now on Android, iPhone and <a href="/app/">the web version</a>.'),
    ('0.12.0', 'December 2026', 'New: small steps for every day. <b>How are you today?</b> Tap worried, lonely, grieving, tired or thankful, and find words from the Bible, a short prayer and where to turn next. <b>Start here</b> is seven short days for anyone new to the Bible, or coming back. <b>The forgiveness walk</b> is seven gentle days with God and a hurt you still carry. <b>Learn by heart</b> fades the words of a verse as you learn it. <b>Bedtime</b> brings a quiet psalm and a timer that stops the reading. There is <b>one kind thing</b> to do each day, a moment to tie your prayer to, a square to show a friend, and prayer circles can now <b>read together</b>. Your lamp now asks for four days a week, so a missed day never puts it out. Also new: Easy reading, listening to chosen verses, and the Bible in 34 more languages. It is all ready now on Android, iPhone and <a href="/app/">the web version</a>. <b>Before social media</b> is a short guide for iPhone: have your own phone ask you to open the Bible before Instagram, TikTok or any app you choose. It is a reminder, not a lock.'),
    ('0.12.0', 'December 2026', 'Ninth Hour is easier for everyone to use. In Settings, <b>Easy reading</b> makes all the words bigger or bolder, uses clearer letters made for people with low vision, gives strong contrast or a light Bible page, and keeps moving pictures still. In the Bible, choose any verses and tap Listen to these, or Magnify to fill the screen with one verse. The whole Bible can now be read in 34 more languages, marked Bible only: the rest of the app stays in your language. Where nobody has recorded the Bible in a language, you can let your phone read it with its own voice. That is off until you turn it on, and always labelled. People who use a screen reader can now reach each verse on its own. Verse listening uses our recordings by real people in English and Twi. It is ready now on <a href="/app/">the web version</a>, and comes to phones as soon as Google and Apple have approved the new version.'),
    ('0.11.0', 'December 2026', 'New: The Bible Story. Detailed Bible stories for teenagers and adults, told in order from Genesis to Revelation, with the verses beside every part. The first ten are ready, from creation to Abraham and Isaac: God makes everything, the day everything broke, Cain and Abel, Noah and the flood, the tower at Babel, Abram leaves home, Count the stars, Hagar and the God who sees, Sodom and Lot’s wife, and the mountain of Moriah. Each has pictures, the full passage to open, a puzzle, questions and something to talk about. In all eight languages, with more on the way. Find it on the Today screen, under For the family. It arrives as a small update inside version 0.11.0: open Ninth Hour on Wi-Fi for a few minutes, then close and reopen it.'),
    ('0.11.0', 'December 2026', 'New: celebrate the holy days together. On Christmas Day the Today screen shows a greeting and a way to celebrate in about ten minutes: tell the story from Luke 2, talk with the children, sing and pray. You can also make a greeting card with your name on it to send to family and friends. Watchnight on 31 December and New Year’s Day follow, with a countdown to midnight and a verse to choose for the year. In all eight languages. It arrives as a small update inside version 0.11.0: open Ninth Hour on Wi-Fi for a few minutes, then close and reopen it.'),
    ('0.11.0', 'December 2026', 'New: Grown-ups. Short, Bible-centred help for adult life in all eight languages: marriage, fathers, raising children, single parents and step-families, family money, grown-up life, mind and heart, freedom from addiction, older families and grief. There are 71 short articles with pictures, something to try this week and questions to talk over, plus six check-ups that suggest where to begin and helplines by country. You can also ask privately for personal counsel and prayer. Find it on the Today screen under the family card. It arrives as a small update inside version 0.11.0: open Ninth Hour on Wi-Fi, then close and reopen it.'),
    ('0.11.0', 'December 2026', 'Ninth Hour now speaks eight languages: English, French, Asante Twi, German, Portuguese, Swahili, Arabic and Hebrew. Change yours in Settings. Every part of the app is in each language, including the Bible, the daily devotional, Messages, kids, teens and Sunday school. Each devotional you share now has its own page and picture, and each Message you share shows its own picture. Ninth Hour is free on <a href="https://apps.apple.com/app/id6839584853">the App Store</a>, <a href="https://play.google.com/store/apps/details?id=org.ninthhour.app">Google Play</a> and <a href="/app/">your computer</a>.'),
    ('0.10.19', 'December 2026', 'New: Messages. A new Bible teaching every day, with pictures to help you follow it, the Bible verses it stands on (tap one to read it in context), a prayer and questions to think over. Choose a topic such as Perfection, Faith, Marriage or Love and brotherly kindness, or search. Find it in the Bible tab, or read it here at <a href="/messages/">ninthhour.org/messages</a>. Songs of the Hours now link to everything else: sing the song for the chapter you are reading, today\u2019s devotional, your Sunday school lesson and each prayer time. Practise your own part, hold a line to repeat it, play along at A = 440, and musicians can follow the lead sheet. Ninth Hour is free on <a href="https://apps.apple.com/app/id6839584853">the App Store</a> and <a href="https://play.google.com/store/apps/details?id=org.ninthhour.app">Google Play</a>.'),
    ('0.10.18', 'December 2026', 'New: Songs of the Hours. Each week a new song to sing along with, the way the early church sang the psalms: a leader sings a line and everyone answers. Words scroll as the song plays, with your part shown in gold, and you can tap any line to sing from there. The first song is Psalm 121, Our Help Is in the Lord, from Thursday 17 December. Find it on the Today screen. Also: a new Sunday school lesson every week for preschool, children, teenagers and adults. Ninth Hour is free on <a href="https://apps.apple.com/app/id6839584853">the App Store</a> and <a href="https://play.google.com/store/apps/details?id=org.ninthhour.app">Google Play</a>.'),
    ('0.10.17', 'December 2026', 'Sunday school now brings a new lesson every week for preschool, children, teenagers and adults. Each one is ready a week ahead so teachers can prepare, with teaching pictures to show the class full screen, what to read before the class, step-by-step directions, questions and something for the week at home. Also new for families: 12 picture-book Bible stories for children and Bible lessons for teenagers. You can give a one-off gift in the app to help keep Ninth Hour free (it unlocks nothing extra), or give any amount on our <a href="/give/">giving page</a>. Ninth Hour works in your web browser at <a href="/app/">ninthhour.org/app</a>, and Bible readings no longer go quiet part-way through a chapter.'),
    ('0.10.16', 'December 2026', 'New for families: 12 picture-book Bible stories for children, with a memory verse and a question to talk about; Bible lessons for teenagers; and 16 ready-to-teach Sunday school guides for preschool, children, teenagers and adults. You can now give a one-off gift in the app to help keep Ninth Hour free for everyone (it unlocks nothing extra), or give any amount on our <a href="/give/">giving page</a>. Ninth Hour now also works in your web browser at <a href="/app/">ninthhour.org/app</a>. And Bible readings no longer go quiet part-way through a chapter.'),
    ('0.10.15', 'December 2026', 'Every prayer time now has its own call sound: the cockerel before dawn, birdsong in the early morning, the shofar at the morning sacrifice, the church bell at the third hour, silver trumpets at noon, the long shofar at the ninth hour, the harp at the evening sacrifice, the hand bell for the family altar, a new shepherd’s pipe at bedtime and the semantron at midnight. You can still choose your own sound for any hour in Settings.'),
    ('0.10.14', 'December 2026', 'Calls to prayer now ring 3 times instead of once. On iPhone (iOS 26 and later), turn on Loud calls in Settings and each call rings like an alarm, even when your phone is on silent or in Focus, with a Stop button on the lock screen.'),
    ('0.10.13', 'December 2026', 'Calls to prayer now go quiet the moment you tap “Stop sound”, and opening Ninth Hour while a call is sounding quiets it too.'),
    ('0.10.12', 'December 2026', 'Reading plans: the Bible in a year, the New Testament in 90 days, the Gospels in 30 days, Psalms and Proverbs in a month, and 7-day plans on prayer, faith, peace and healing. Tick off each day at your own pace. Prayer circles: start a private group with family and friends, invite them with a code, share what to pray for and tap “I prayed”. Backup and sync: when you’re signed in, your highlights, notes, bookmarks and reading plans are saved to your account and follow you to a new phone. You’ll also hear when someone has prayed for you, and the app works better with screen readers.'),
    ('0.10.11', 'December 2026', 'Verse pictures: select verses and tap Image to make a picture of them. Choose from six backgrounds, square for a post or tall for your status, and share it anywhere. Today’s word on your home screen: add the Ninth Hour widget to see the day’s verse every time you unlock your phone.'),
    ('0.10.10', 'December 2026', 'Ninth Hour is now free for everyone: every prayer plan, the full daily readings, every prayer length and all the call sounds, with nothing to buy. If you had Premium, it stops at its next renewal and you keep everything.'),
    ('0.10.8', 'December 2026', 'Daily devotionals: a short teaching every day on prayer and the Word, written for Ninth Hour, with the Bible verse, a prayer and a question to think about. Find it on the Today page.'),
    ('0.10.7', 'December 2026', 'Listening chapter after chapter is now smooth: the next chapter starts the moment one ends, and the words on screen stay with the reading, even with your phone locked.'),
    ('0.10.6', 'December 2026', 'Keep listening: when a chapter finishes reading aloud, Ninth Hour now carries on to the next chapter by itself, one after another, until you stop. You can turn this off with the switch under the listen button.'),
    ('0.10.5', 'December 2026', 'Easier typing: the keyboard no longer covers the box you are writing in, whether you are asking for prayer, creating an account, sharing a testimony or writing in your journal. The prayer topics are also easier to read.'),
    ('0.10.4', 'December 2026', 'Share a whole chapter: tap ↗ at the top of any chapter, or “Whole chapter” when you select verses, to send the full chapter with every verse numbered.'),
    ('0.10.3', 'December 2026', 'Ask for prayer: send a request to the Ninth Hour prayer team and receive a verse of encouragement straight away, a reference number, and a note when the team has prayed for you. Your requests stay private. Testimonies: share what God has done, with up to two photos, and be encouraged by others. You only need an account for these, and you can delete it at any time.'),
    ('0.10.2', 'December 2026', 'Clearer Premium: the prayer plans now say “Included in Premium”, since one subscription unlocks every plan. On iPhone, the Premium screen now shows the 7-day free trial.'),
    ('0.10.1', 'December 2026', 'Friendlier notifications: your first call each morning now brings today’s word with a question to carry through the day. Through December, an Advent walk leads you day by day from the promise of Isaiah to the manger on Christmas Day. And if you have been away for a few days, a kind note invites you back, never a telling-off. You can turn these off in Settings.'),
    ('0.10.0', 'December 2026', 'A prayer list: write down what you are praying for, see your requests in each time of prayer, and mark the prayers God has answered. Each hour now has its own pattern: offer the day in the morning, pray the Lord’s Prayer line by line at midday, and look back over the day at night. Start listening from any verse, and pause or carry on from your lock screen. Each book of the Bible opens with a short introduction. One missed day a week no longer puts your lamp out. Outside the UK, you can now choose the King James Version.'),
    ('0.9.8', 'November 2026', 'A new welcome: the first time you open Ninth Hour, night turns to dawn, a bell rings, and a glowing light leads you through a few slow breaths before you begin. Ninth Hour is now on iPhone too.'),
    ('0.9.7', 'November 2026', 'Ninth Hour now speaks French: choose Français in Settings for the whole app, the prayers and the full Bible in the Louis Segond 1910, with the words of Jesus in red. Listening in French is coming soon.'),
    ('0.9.6', 'November 2026', 'Ninth Hour now tells you when a new version is ready and updates in the background while you carry on, so you always have the latest.'),
    ('0.9.5', 'November 2026', 'In English, the highlighted verse now follows Bob Souer\u2019s voice as he reads.'),
    ('0.9.4', 'November 2026', 'Today\u2019s word is simpler: read the verse yourself, with a short saying to think on underneath, and share it with one tap.'),
    ('0.9.3', 'November 2026', 'Every word is read by a real human voice: "Listen to today\u2019s word" now opens the verse in the Bible and plays the recorded reading, in English and in Twi.'),
    ('0.9.2', 'November 2026', 'The complete Twi Bible: every verse is now there, with Twi section headings and Psalm titles, and the words of Jesus in red in Twi. Lists such as the kings in Joshua are easier to read, and a few words that ran together are fixed.'),
    ('0.9.1', 'November 2026', 'Listen to the whole Bible in Twi: every chapter of all 66 books is read aloud in Asante Twi, with each verse lighting up as it is read.'),
    ('0.9.0', 'November 2026', 'The whole Bible: all 66 books in English and Twi, with section headings and the words of Jesus in red. Write notes on verses, save verses, follow related verses, search, and carry on where you stopped. Every English chapter can be read aloud.'),
    ('0.8.0', 'November 2026', 'Ninth Hour now speaks Twi (Asante): choose English or Twi in Settings, with the Twi Bible (Nkwa Asɛm).'),
    ('0.7.6', 'November 2026', 'Bible chapters are now read aloud by Bob Souer, a professional Bible narrator, instead of the phone&rsquo;s voice. Today&rsquo;s chapters are kept on your phone so you can listen offline, and the verse being read is highlighted as you go.'),
    ('0.7.5', 'November 2026', 'Calls to prayer ring three times at full alarm volume, even when your phone is turned down. Verses you tap are now clearly marked before you colour or share them.'),
    ('0.7.4', 'November 2026', 'Tap verses to colour them in five colours, copy them, or share them as text or a picture. The app now turns sideways and works on tablets.'),
    ('0.7.2', 'November 2026', 'Listen to Bible chapters and today&rsquo;s word read aloud, with slower and faster speeds. Calls to prayer now play their sound.'),
    ('0.6.0', 'November 2026', 'Ninth Hour arrives on Google Play.'),
]

HOURS = [('Before the day', 'Mark 1:35'), ('Morning sacrifice', 'Lamentations 3:22–23'), ('The third hour', 'Acts 2:15'),
         ('The sixth hour', 'Acts 10:9'), ('The ninth hour', 'Acts 3:1'), ('Evening sacrifice', 'Psalm 141:2'),
         ('Family altar', 'Joshua 24:15'), ('Midnight watch', 'Acts 16:25')]

home = f"""
<section class="hero"><div class="wrap">
<div><h1>Ninth Hour</h1><p class="tag">Prayer &amp; Devotion</p>
<p class="lead">Pray at the hours God's people have kept since Bible times, and read His Word every day. A calm, beautiful companion for your walk with God.</p>
<a class="btn" href="{PLAY}">▶ Get it on Google Play</a> <a class="btn" href="{APPSTORE}"> Download on the App Store</a> <a class="btn" href="/app/">🌐 Use it in your browser</a>
<p class="small">On your phone, tablet and computer (iPhone, iPad, Android and any web browser) &middot; Free, with nothing to buy</p></div>
<img class="phone" src="img/1-today.jpg" alt="Ninth Hour Today screen" width="300">
</div></section>

<section id="features"><div class="wrap">
<h2>Built to keep you praying</h2>
<p class="sub">Everything in Ninth Hour has one aim: to help you pray without ceasing and stay in the Word.</p>
<div class="grid">{''.join(f'<div class="card"><div class="i">{i}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in FEATURES)}</div>
</div></section>

<section id="new"><div class="wrap">
<h2>What&rsquo;s new</h2>
<p class="sub">The latest update. Update the app from Google Play or the App Store to get it.</p>
<div class="news">{''.join(f'<div class="card"><h3>Version {v} <span class="when">{d}</span></h3><p>{t}</p></div>' for v, d, t in RELEASES[:1])}</div>
</div></section>

<section><div class="wrap"><div class="shots">
{''.join(f'<img src="img/{n}.jpg" alt="" loading="lazy">' for n in ['1-today', '2-walk', '3-prayer', '4-word', '5-journey', '6-welcome'])}
</div></div></section>

<section><div class="wrap">
<h2>The ancient hours of prayer</h2>
<p class="sub">Peter and John went up to the temple at the ninth hour, the hour of prayer. Choose a plan (Daniel, the Apostles, Seven times a day or the Watchman) and Ninth Hour calls you at each hour.</p>
<div class="hours">{''.join(f'<div class="hour"><b>{a}</b><span>{b}</span></div>' for a, b in HOURS)}</div>
</div></section>

<section id="family"><div class="wrap">
<h2>For the whole family</h2>
<p class="sub"><b>The Bible Story</b>: the Bible told in detail from Genesis onwards for teenagers and adults, with verses, pictures, puzzles and questions. <b>Kids Bible stories</b>: picture books children can read and follow, with a memory verse and a question to talk about. <b>Teens</b>: short Bible lessons on honouring parents, friendships, purity, marriage, wisdom and hard work. <b>Sunday school</b>: ready-to-teach lesson plans for preschool, children, teenagers and adults. <b>Grown-ups</b>: short, Bible-centred help for marriage, parenting, money, hard times and grief, with private counsel and prayer.</p>
</div></section>

<section><div class="wrap"><p class="verse">“Peter and John were going up into the temple at the hour of prayer, the ninth hour.”<small>Acts 3:1 (World English Bible)</small></p></div></section>

<section id="watch"><div class="wrap">
<h2>Watch and pray with us</h2>
<p class="sub">Three new videos every day: a verse of the day each morning, a Bible cartoon for the family at lunchtime, and every evening the Bible story from Genesis to Revelation, church history, songs to sing along with, guided prayers and teaching.</p>
<a class="btn" href="https://www.youtube.com/@ninthhourapp">▶ Ninth Hour on YouTube</a> <a class="btn" href="https://www.tiktok.com/@ninthhourapp">♪ Ninth Hour on TikTok</a>
</div></section>

<section id="free"><div class="wrap">
<h2>Free for everyone</h2>
<p class="sub">Every prayer plan, the full daily readings, every prayer length, all the call sounds and the daily devotional are free. No subscription, no adverts, nothing to buy. Use it on your phone, your tablet or your computer: everything works the same everywhere. If it blesses you, you can <a href="/give/">support Ninth Hour</a> with a gift of any amount.</p>
<a class="btn" href="{PLAY}">▶ Get it on Google Play</a> <a class="btn" href="{APPSTORE}"> Download on the App Store</a> <a class="btn" href="/app/">🌐 Use it in your browser</a>
</div></section>
"""

(ROOT / 'index.html').write_text(page('Ninth Hour: Prayer & Devotion', 'Pray at the ancient hours and read the Word daily. Calls to prayer, guided prayer, daily Bible reading and a journey that keeps your lamp burning.', home))

for slug, title in [('privacy', 'Privacy Policy'), ('terms', 'Terms of Use')]:
    frag = (LEGAL / f'{slug}.html').read_text()
    body = f'<main class="legal"><h1>{title}</h1>{frag}</main>'
    d = ROOT / slug
    d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(page(f'{title} | Ninth Hour', f'Ninth Hour {title.lower()}.', body, 1))

DELETE = '''<main class="legal"><h1>Delete your Ninth Hour account</h1>
<p>You only have a Ninth Hour account if you signed up to send prayer requests, ask for counsel or share testimonies. Deleting it removes your account, your name and email, your prayer requests with their updates, your counsel requests and their answers, your testimonies and their photos, and your backup of highlights, notes and reading plans.</p>
<h2>In the app</h2>
<ol><li>Open Ninth Hour and tap <b>Ask for prayer</b>.</li><li>Tap your name (👤) at the top right.</li><li>Tap <b>Delete my account</b>, enter your password and confirm.</li></ol>
<p>Everything is deleted straight away.</p>
<h2>Without the app</h2>
<p>Email <a href="mailto:hello@ninthhour.org?subject=Delete%20my%20Ninth%20Hour%20account">hello@ninthhour.org</a> from the address you signed up with and ask us to delete your account. We will delete it and everything above within 30 days and confirm by email.</p>
<p>Your prayer record, reading and journal stay only on your phone and are removed when you uninstall the app.</p></main>'''
d = ROOT / 'delete-account'
d.mkdir(exist_ok=True)
(d / 'index.html').write_text(page('Delete your account | Ninth Hour', 'How to delete your Ninth Hour account and data.', DELETE, 1))


# ---- Give: any amount, on the website (gifts inside the phone apps go through Google Play / the App Store) ----
# GIVE_LINK is the card/PayPal payment link; "{amount}" is replaced by the amount the donor types (e.g. 12.50).
# Leave it empty and the page says online giving opens soon.
GIVE_LINK = 'https://paypal.me/ninthhour/{amount}GBP'
GIVE = f"""<main class="legal"><h1>Support Ninth Hour</h1>
<p>Ninth Hour is free, with no adverts, for everyone. If it has blessed you, a gift helps us keep it free and keep adding Bible stories, lessons and features for families everywhere.</p>
<div id="give" style="margin:28px 0;padding:22px;border-radius:20px;background:rgba(245,196,81,.10)">
<label for="amt" style="font-weight:800;color:var(--gold)">Your gift (£)</label>
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:12px 0">
<button type="button" class="amt" data-v="5">£5</button><button type="button" class="amt" data-v="10">£10</button><button type="button" class="amt" data-v="25">£25</button><button type="button" class="amt" data-v="50">£50</button>
</div>
<input id="amt" type="number" inputmode="decimal" min="1" step="0.01" placeholder="Type any amount" style="width:100%;font-size:22px;padding:14px;border-radius:14px;border:1px solid rgba(255,255,255,.25);background:rgba(0,0,0,.25);color:#fff">
<p id="msg" class="small" style="min-height:1.4em"></p>
<button id="go" type="button" class="btn" style="border:0;cursor:pointer">❤️ Give</button>
</div>
<p class="small">Honesty Sales Ltd, which makes Ninth Hour, is not a registered charity, so gifts are not tax-deductible. A gift unlocks nothing extra: everything in Ninth Hour stays free. In the phone app you can also give through Google Play or the App Store.</p>
<p class="small">Questions? <a href="mailto:hello@ninthhour.org">hello@ninthhour.org</a></p>
</main>
<style>.amt{{font:inherit;font-weight:800;font-size:18px;padding:12px 18px;border-radius:14px;border:1px solid rgba(245,196,81,.5);background:transparent;color:#fff;cursor:pointer}}.amt.on{{background:var(--gold);color:#1B1446}}</style>
<script>
(function(){{
  var LINK = {GIVE_LINK!r};
  var amt = document.getElementById('amt'), go = document.getElementById('go'), msg = document.getElementById('msg');
  var q = new URLSearchParams(location.search).get('amount'); if (q) amt.value = q;
  function pick(v){{ amt.value = v; update(); }}
  document.querySelectorAll('.amt').forEach(function(b){{ b.onclick = function(){{ pick(b.dataset.v); }}; }});
  function update(){{
    var v = parseFloat(amt.value);
    document.querySelectorAll('.amt').forEach(function(b){{ b.classList.toggle('on', parseFloat(b.dataset.v) === v); }});
    go.textContent = v >= 1 ? '❤️ Give £' + v.toFixed(2).replace(/[.]00$/, '') : '❤️ Give';
  }}
  amt.oninput = update; update();
  go.onclick = function(){{
    var v = parseFloat(amt.value);
    if (!(v >= 1)) {{ msg.textContent = 'Please enter an amount of £1 or more.'; return; }}
    if (!LINK) {{ msg.textContent = 'Online giving opens very soon. Thank you for your kindness!'; return; }}
    location.href = LINK.replace('{{amount}}', v.toFixed(2));
  }};
}})();
</script>"""
d = ROOT / 'give'
d.mkdir(exist_ok=True)
(d / 'index.html').write_text(page('Support Ninth Hour | Ninth Hour', 'Give any amount to help keep Ninth Hour free for everyone.', GIVE, 1))

(ROOT / 'CNAME').write_text('ninthhour.org\n')
(ROOT / '.nojekyll').write_text('')  # keeps app/_expo (the web app's code) on GitHub Pages
# Pages inside the web app (/app/...) are opened by the app itself: GitHub Pages sends them here, so load the app.
APP_FALLBACK = '<script>if(location.pathname.indexOf("/app/")===0){fetch("/app/index.html").then(function(r){return r.text()}).then(function(h){document.open();document.write(h);document.close();});}</script>'
(ROOT / '404.html').write_text(page('Not found | Ninth Hour', 'Page not found', APP_FALLBACK + '<main class="legal"><h1>Page not found</h1><p><a href="/">Back to Ninth Hour</a></p></main>'))
print('built')
