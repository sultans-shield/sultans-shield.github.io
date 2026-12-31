# Sultan's Shield apps

Free apps for Quran and salah, at https://sultans-shield.github.io/

- khatm24: the whole Quran in 24 hours
- khatm30days: the whole Quran in a month, with meaning
- hifz365: a Quran memorisation planner
- quranwords: the 151 most used words in the Quran, with flashcards and quizzes. Word data from the Quranic Arabic Corpus (corpus.quran.com), via github.com/mustafa0x/quran-morphology
- wudhureconnect: an illustrated Hanafi wudhu guide, with sources
- salahreconnect: an illustrated Hanafi salah guide, with Witr and Dua Qunoot, with sources
- waqtreconnect: Time Reconnect (was Waqt Reconnect), a day planner built around salah
- amanahreconnect: Wealth Reconnect (was Amanah Reconnect), a family preparation record, money tracker and Hanafi Zakat calculator. Sends nothing and keeps no screen time tally
- duareconnect: daily duas and adhkar by time and occasion, each with its source. Not yet reviewed by a scholar. Sends nothing and keeps no screen time tally
- seerahreconnect: thirty daily steps through the Prophet's life, from Yaqeen Institute with sunnah.com as backup. Not yet reviewed by a scholar. Sends nothing and keeps no screen time tally. Not in live/build.py's lists yet
- flight-salah: prayer times on a flight. sw.js keeps it working offline

The apps don't send usage counts. The small screen time script on most pages only adds to `ss_time` in the phone's own storage, for the /screentime/ page. The Khatm30days league is the only feature that stores anything online.

## Dev and live

This repository's GitHub Pages site is the dev site. The live site, https://rabbreconnect.co.uk, is built from it into `live/site` by `python3 live/build.py . live/site` and published by Cloudflare when that is pushed to main. Don't set a custom domain in GitHub Pages: it would affect the dev address.
