Build files for the site. stories_eg.json is the full story data (text, lesson, quiz, sources); stories.py is the base story structure and eg_text.py the Egyptian texts; build_eg.py merges them into data.js; pack.py builds the parent review pack from stories_eg.json.
The scripts expect these files in /downloads and write data.js and review.html there; copy them back before running.
