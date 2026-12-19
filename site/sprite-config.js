// Essential OS configuration for the vendored Sprite widget.
//
// Source: https://github.com/luishowin/sprite (commit 559a856, Sprite 3)
// The widget files in site/sprite/ are unmodified copies. Site-specific copy
// lives here so updating Sprite stays a file copy.
//
// The Fireworks API key is held by the Cloudflare Worker at apiUrl. It never
// exists in this repository or in the browser.

// Pages live in folders, so links are built from where this file is served.
var ESSENTIAL_SITE = new URL(".", document.currentScript.src).href;

window.SPRITE_CONFIG = {
  apiUrl: "https://essential-os-sprite.howin329.workers.dev",

  // Essential OS is not Beben Design. Never fall back to that site's
  // dialogue set when the Worker is unreachable.
  offline: false,
  offlineText:
    "I can't reach my brain right now, so I can't answer questions. " +
    "The site still works: <a href=\"" + ESSENTIAL_SITE + "tour/\">take the tour</a>, " +
    "<a href=\"" + ESSENTIAL_SITE + "apps/\">try the apps</a> or " +
    "<a href=\"" + ESSENTIAL_SITE + "about/#help\">see how to help</a>.",

  maxHistory: 12,

  greeting:
    "Hi, I'm Sprite. I can explain Essential OS, point you to what is real " +
    "and what is only a study, or show you how to help. Ask me anything.",

  // Played once, the first time a visitor opens the chat. The built-in script
  // promises a person to talk to; this project is one person and cannot.
  intro: [
    { emotion: "waving", text: "Hi there. I'm Sprite." },
    { emotion: "presenting", text: "I know this project: what Essential OS is, what already works, and what is still only an idea." },
    { emotion: "directions", text: "Ask in your own words and I'll point you to the right place. If I'm not sure, I'll say so." },
    { emotion: "welcoming", text: "So, where shall we start?" },
  ],

  chips: [
    "What is Essential OS?",
    "What can I try today?",
    "How can I help?",
  ],

  pillTexts: [
    "Ask about Essential OS",
    "Need a pointer?",
    "I know this project",
  ],

  // Pages used by navigateTo(). Old chapter links, which the deployed Worker
  // still sends, are forwarded by theme.js.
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
