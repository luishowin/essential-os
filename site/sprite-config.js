// KN0001 configuration for the vendored Sprite widget.
//
// Source: https://github.com/luishowin/sprite (branch site-script, Sprite 3)
// The widget files in site/sprite/ are unmodified copies. Site-specific copy
// lives here so updating Sprite stays a file copy.
//
// Sprite answers from the script at the end of this file, in the browser.
// The Cloudflare Worker in worker/ is disconnected: apiUrl is empty, so no
// message leaves the page. To reconnect it, set apiUrl back to
// "https://essential-os-sprite.howin329.workers.dev" and change the privacy
// answer here and on the About page.

// Pages live in folders, so links are built from where this file is served.
var ESSENTIAL_SITE = new URL(".", document.currentScript.src).href;

window.SPRITE_CONFIG = {
  apiUrl: "",

  // KN0001 is not Beben Design. Never fall back to that site's
  // dialogue set: the script below replaces it.
  offline: false,
  offlineText:
    "I can only answer from a short script right now. " +
    "The site has the rest: <a href=\"" + ESSENTIAL_SITE + "tour/\">take the tour</a>, " +
    "<a href=\"" + ESSENTIAL_SITE + "apps/\">try the apps</a> or " +
    "<a href=\"" + ESSENTIAL_SITE + "about/#help\">see how to help</a>.",

  maxHistory: 12,

  greeting:
    "Hi, I'm Sprite. I can explain KN0001, point you to what is real " +
    "and what is only a study, or show you how to help. Ask me a question.",

  // Played once, the first time a visitor opens the chat. The built-in script
  // promises a person to talk to; this project is one person and cannot.
  intro: [
    { emotion: "waving", text: "Hi there. I'm Sprite." },
    { emotion: "presenting", text: "I know this project: what KN0001 is, what already works, and what is still only an idea." },
    { emotion: "directions", text: "Ask in your own words and I'll point you to the right place. I answer from a short script, so if I'm not sure, I'll say so." },
    { emotion: "welcoming", text: "So, where shall we start?" },
  ],

  chips: [
    "What is KN0001?",
    "What can I try today?",
    "How can I help?",
  ],

  // The launcher shows one standing question. Pressing it asks it (main.js).
  pillTexts: ["How far along is it?"],

  // Pages used by navigateTo(). Old chapter links are forwarded by theme.js.
  sections: {
    home: ESSENTIAL_SITE,
    tour: ESSENTIAL_SITE + "tour/",
    apps: ESSENTIAL_SITE + "apps/",
    progress: ESSENTIAL_SITE + "progress/",
    about: ESSENTIAL_SITE + "about/",
    support: ESSENTIAL_SITE + "about/#help",
  },

  // Origins Sprite is allowed to link to from a reply. Everything else is
  // rendered as plain text.
  linkHosts: [
    "https://github.com/luishowin",
    "https://luishowin.github.io",
  ],
};

// ── The script ─────────────────────────────────────────────────────────────
// Sprite's answers while there is no live brain. Facts come from sprite.md and
// the pages; keep the three in step. Rules from sprite.md hold here too: one
// to four short sentences, no em dashes, at most one link, nothing invented.
// Each topic is scored against the question, so patterns can overlap: the
// topic that matches more of the question wins.
(function () {
  var C = window.SPRITE_CONFIG;
  var page = function (path, label) { return "[" + label + "](" + ESSENTIAL_SITE + path + ")"; };
  var GH = "https://github.com/luishowin/";
  var say = function (text, emotion, chips) { return { text: text, emotion: emotion, chips: chips }; };

  C.dialogues = {
    greeting: {
      patterns: [/^(hey|hello|hi|hiya|howdy|yo|hola|good (morning|afternoon|evening))\b/],
      weight: 0.6,
      responses: [
        say("Hi! Ask me what KN0001 is, what you can try today, or how to help.", "waving", ["What is KN0001?", "What can I try today?", "How can I help?"]),
        say("Hello again. What would you like to know?", "welcoming", ["Is it ready?", "Which apps work?", "Who makes it?"]),
      ],
    },
    what: {
      patterns: [/\bwhat('s| is)? (k[ -]?n[ -]?(0*1|one)|essential( os)?|this( project| site)?|it)\b/, /^(explain( it)?|tell me (more|about it)|overview|summary|in short)\b/, /\b(k[ -]?n[ -]?(0*1|one)|essential os)\b/],
      responses: [
        say("KN0001 is an open-source computer system built by one person, Luis Howin, toward 2030. Underneath is Fedora Linux; the desktop and the everyday apps on top are its own. It is a personal project, not a product or a company. The " + page("tour/", "tour") + " shows it in pictures.", "presenting", ["What can I try today?", "Is it ready?"]),
        say("In one line: a computer that is capable without being complicated, and yours without being closed. Its desktop runs on one real laptop; the full system is a test version in a virtual machine for now. Start with the " + page("tour/", "tour") + ".", "presenting"),
      ],
    },
    name: {
      patterns: [/\b(what does|meaning of|mean(ing)? by|pronounce|say|why) (k[ -]?n[ -]?(0*1|one)|essential os)\b/, /\bk[ -]?n[ -]?(0*1|one) (means?|stands? for)\b/, /\bwhat does (it|the name|this name) (mean|stand for)\b/, /\b(the|its|old|new|former|project'?s?) name\b/, /\bwhy (is|was) (it|this|the project) (called|renamed)\b/, /\b(renamed|used to be( called)?( essential( os)?)?|formerly)\b/, /\bwhat('s| is) it called\b/, /\bpronounce\b/],
      responses: [
        say("It's KN0001, said K-N-One, and it's made by Howin. It used to be called Essential OS.", "presenting", ["What is KN0001?"]),
      ],
    },
    try: {
      patterns: [/\b(try|test|play with|demo|use it|use essential|see it|look at it|hands on)\b/, /\bwhat can i\b/],
      responses: [
        say("All 24 apps open in your browser on the " + page("apps/", "Apps page") + ", with made-up data. The 20 marked Works today use real files or data in the test version; the other 4 are concepts you can click through.", "pointing", ["Can I download it?", "Which apps work?"]),
        say("The quickest way is the " + page("apps/", "Apps page") + ": every app runs in the browser, nothing to install. For the whole system, the " + page("tour/", "tour") + " has real screenshots.", "directions"),
      ],
    },
    download: {
      patterns: [/\b(download|install|iso|usb|get it|installer|run it on|put it on)\b/],
      weight: 1.3,
      responses: [
        say("Not yet. There is no download, because it is not safe to depend on: the full system has only run in a virtual machine, and it has no disk encryption, updates or rollback. You can " + page("apps/", "try the apps in your browser") + " meanwhile.", "concerned", ["When will it be ready?", "What can I try today?"]),
      ],
    },
    ready: {
      patterns: [/\b(ready|release|released|when|date|eta|launch|soon|stable|0\.1|version 1|1\.0)\b/],
      responses: [
        say("There is no date. Nine stages lead to a version that lasts, and each ends when its test passes, not on a day. Version 0.1, the first stable one, needs ten real computers to pass one checklist. " + page("progress/#stages", "See where it is") + ".", "thinking", ["Will it run on my computer?", "How can I help?"]),
      ],
    },
    computer: {
      patterns: [/\b(my (computer|laptop|pc|machine)|hardware|requirements?|specs?|intel|amd|nvidia|gpu|ram|run on)\b/],
      responses: [
        say("Nobody knows yet: the desktop runs on one real laptop, but the full system has only run in a virtual machine. Before 0.1, ten real computers have to pass the same checklist, including Intel and AMD machines. If you can lend one, there is a [hardware form](" + GH + "essential-os/issues/new?template=hardware_report.yml).", "unsure", ["How can I help?"]),
      ],
    },
    apps: {
      patterns: [/\b(apps?|applications?|programs?|software|which (ones|apps)|works? today|real data)\b/, /\b(files|photos|camera|notes|calendar|clock|alarms?|weather|recorder|colou?r picker|health|bible|task manager|calculator)\b/],
      responses: [
        say("In the test version, 20 apps use real data: Files, Photos, Camera, Notes, Calendar, Clock, Weather, Sound Recorder, Docs, Code, Color Picker, Fonts, Glyphs, Help, Health, Bible, Settings, Software, Task Manager and Calculator. Terminal and Firefox are programs that already existed. The other 4 run on sample data, marked Concept on the " + page("apps/", "Apps page") + ".", "presenting", ["Can I download it?", "What is the preview?"]),
      ],
    },
    preview: {
      patterns: [/\b(preview|test version|virtual machine|vm|bootable|desktop|login|wayfire|quickshell)\b/],
      responses: [
        say("The test version is the newest work, from December 2026. It installs from a disc image in a virtual machine, asks you to log in, and runs its own desktop and 24 apps in real windows. The desktop on its own is also in everyday use on one real laptop, on ordinary Fedora. It is an experiment, not a release, and it is not published yet. The " + page("tour/", "tour") + " has screenshots.", "presenting", ["How fast is it?", "Which apps work?"]),
      ],
    },
    speed: {
      patterns: [/\b(fast|speed|slow|quick|boot(s|ing)?|start(s)? up|how long|seconds|memory|size|measure(d|ments?)?|benchmarks?|performance)\b/],
      responses: [
        say("Measured in a virtual machine on one laptop: about 8 seconds to install, 7 from power-on to login, and 1.3 from password to desktop. The goal for 0.1, on real computers, is 1 second from password to desktop and at most 4 GB of memory. Details are on " + page("progress/", "Progress") + ".", "presenting"),
      ],
    },
    progress: {
      patterns: [/\b(progress|status|how far|what('s| is) (done|missing|left|working)|missing|roadmap|stages?|plan)\b/],
      responses: [
        say("KN0001 is still a test version. Working: it installs and runs its own desktop and apps in a virtual machine, and the desktop on its own is in everyday use on a real laptop. Missing: disk encryption, updates and rollback, dual boot, the assistant, and the full system on a real computer. " + page("progress/", "Progress") + " has the whole list.", "presenting", ["When will it be ready?"]),
      ],
    },
    linux: {
      patterns: [/\b(linux|fedora|distro|distribution|based on|kernel|ubuntu|arch|omarchy|gnome|kde)\b/],
      responses: [
        say("Yes, it is Linux. Underneath is Fedora, which people have trusted for years; the desktop and the everyday apps on top are KN0001's own. Omarchy was an inspiration, especially the idea that you can build what you need, but there is no affiliation.", "presenting"),
      ],
    },
    cost: {
      patterns: [/\b(cost|price|pay|free|buy|purchase|money|licen[cs]e|mit|open source|open-source)\b/],
      responses: [
        say("It costs nothing. It is open source under the MIT licence, so you may use it, change it and share it. Sponsoring is optional and buys no say over the plans.", "happy", ["How can I help?"]),
      ],
    },
    ai: {
      patterns: [/\b(ai|assistant|llm|model|chatgpt|intelligen(t|ce)|agent)\b/],
      responses: [
        say("Sam is the assistant, in two halves. Search works today and never goes online. The half that would talk with you and act for you is planned and optional: files, search, settings and every app must work without it.", "presenting", ["What is Sam?", "Do I have to use AI?"]),
        say("No, you never have to use AI. The half of Sam that would act for you is planned and optional, and everything has to work without it.", "acknowledging"),
      ],
    },
    ida: {
      patterns: [/\bida\b/],
      weight: 2,
      responses: [
        say("Ida is an earlier name. Since December 2026 there is one assistant, called Sam. Ida Core, an early launcher for Fedora, is still on [GitHub](" + GH + "ida), and its code will become the half of Sam that acts for you.", "presenting", ["What is Sam?", "Do I have to use AI?"]),
      ],
    },
    sam: {
      patterns: [/\bsam\b/, /\b(search|find files)\b/],
      responses: [
        say("Sam is the assistant, and today the part that works is search: it answers questions about the computer itself, such as files, apps, settings or Wi-Fi, without going online. A second half that acts for you is planned and optional. The code is on [GitHub](" + GH + "sam).", "searching"),
      ],
    },
    slate: {
      patterns: [/\b(slate|laptop of (its|your) own|own hardware|device|keyboard)\b/],
      responses: [
        say("SLATE is a direction for hardware one day, not a product. Its 999 g and 13-inch display are design targets, nothing more. " + page("about/#slate", "About") + " has the idea.", "idea"),
      ],
    },
    who: {
      patterns: [/\b(who (makes|made|built|is behind|runs)|creator|author|luis|team|company|developers?|one person)\b/],
      responses: [
        say("One person, Luis Howin, makes it, as a personal project. There is no team, no company and no commercial support. " + page("about/", "About") + " explains why.", "presenting", ["How can I help?"]),
      ],
    },
    help: {
      patterns: [/\b(help|contribute|get involved|volunteer|support (it|the project|you))\b/, /\bhow can i\b/],
      responses: [
        say("Five ways: offer a computer for testing, try the apps and say what felt wrong, translate, sponsor the work, or tell someone. They are on " + page("about/#help", "ways to help") + ".", "welcoming", ["Sponsor", "Report a bug"]),
      ],
    },
    sponsor: {
      patterns: [/\b(sponsor|donat(e|ion)|fund(ing)?|patreon|tip|credits)\b/],
      weight: 1.3,
      responses: [
        say("Thank you for asking. [GitHub Sponsors](" + GH.replace("luishowin/", "") + "sponsors/luishowin) pays for time first, then AI credits. It does not buy a say over the plans or a guaranteed reply.", "love-like"),
      ],
    },
    bug: {
      patterns: [/\b(bug|broken|issue|report|problem|error|crash|doesn'?t work|not working)\b/],
      weight: 1.3,
      responses: [
        say("Please report it in public on [GitHub Issues](" + GH + "essential-os/issues/new/choose). Say what you ran, what you expected, what happened and the steps; a screenshot helps. Reports are read when there is time, with no promise of a fix.", "focused"),
      ],
    },
    idea: {
      patterns: [/\b(suggest(ion)?|feature|request|idea|wish|feedback|could you add|please add)\b/],
      responses: [
        say("Suggestions are welcome as a [GitHub issue](" + GH + "essential-os/issues/new?template=suggestion.yml). They are all read, though there is no promise one gets built.", "idea"),
      ],
    },
    security: {
      patterns: [/\b(security|vulnerabilit(y|ies)|exploit|cve|disclos(e|ure))\b/],
      weight: 1.5,
      responses: [
        say("Please do not post it in public. Use the [private advisory form](" + GH + "essential-os/security/advisories/new) on GitHub instead.", "determined"),
      ],
    },
    languages: {
      patterns: [/\b(languages?|translat(e|ion)|english|chinese|mandarin|spanish|french|japanese|portuguese|russian|german|swahili)\b/],
      responses: [
        say("The test version is in English. The aim is eight: English, Mandarin Chinese, Spanish, French, Japanese, Portuguese, Russian and German, with more after that. Translating is one of the " + page("about/#help", "ways to help") + ".", "presenting"),
      ],
    },
    privacy: {
      patterns: [/\b(privacy|private|track(ing)?|cookies?|analytics|data|stored?|log(ged|s)?)\b/],
      responses: [
        say("This site has no adverts, no analytics and no fonts from other companies. Right now I answer from a script inside this page, so what you type here never leaves your browser, and the chat is forgotten when you close the tab.", "content"),
      ],
    },
    sprite: {
      patterns: [/\b(who are you|what are you|your name|sprite|are you (an? )?(ai|bot|robot|real|human))\b/],
      weight: 1.4,
      responses: [
        say("I'm Sprite, this site's guide. Right now I answer from a short script written for the site, so I know the common questions well and the rest not at all. When I don't know, I'll point you to a page.", "presenting"),
      ],
    },
    code: {
      patterns: [/\b(github|source|code|repo(sitory)?|build it|developer|builders?)\b/],
      responses: [
        say("The design record and this site are on [GitHub](" + GH + "essential-os). The test version's code is not published yet. " + page("about/#builders", "For people who build things") + " has the links.", "pointing"),
      ],
    },
    thanks: {
      patterns: [/\b(thanks|thank you|thx|cheers|appreciate)\b/],
      weight: 0.8,
      responses: [
        say("You're welcome. Anything else?", "happy-closed"),
        say("Any time.", "happy"),
      ],
    },
    bye: {
      patterns: [/^(bye|goodbye|see you|later|ciao|good night)\b/],
      responses: [say("Bye for now. Thanks for looking around.", "waving")],
    },
    nice: {
      patterns: [/\b(cute|cool|nice|love (it|this|you)|awesome|great|beautiful|amazing)\b/],
      weight: 0.7,
      responses: [
        say("Thank you! A lot of care goes into the details here.", "love-like"),
        say("That's kind. Tell someone about it, it really helps.", "happy"),
      ],
    },
  };

  C.fallbacks = [
    say("I'm not sure about that one, and I'd rather not guess. These I can answer:", "unsure", ["What is KN0001?", "Is it ready?", "How can I help?"]),
    say("That's outside my script. The pages have more: " + page("progress/", "Progress") + " for where things stand, or [GitHub Issues](https://github.com/luishowin/essential-os/issues) to ask the person who builds it.", "curious"),
    say("I don't know that one. Try asking in other words, or pick one of these:", "confused", ["Which apps work?", "Can I download it?", "Who makes it?"]),
  ];
})();
