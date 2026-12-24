# Mod scripts

Everything RBC27 adds on top of the compiled game (`html5game/RetroBowl.js`).
`index.html` loads these in order; that order is also the order wrappers stack.

| Folder | What lives there |
|---|---|
| `core.js` | shared answers every file uses: `RBC27.online()` / `onlineHost()` / `onlineGuest()`, `RBC27.hook()` (one owner per rule), `RBC27.layer()` (register any other wrapper), `RBC27.modifiers()`, `RBC27.knobs()` |
| `tuning.js` | knob values, shipped defaults, this device's debug overrides, `RBC27Knobs.knob()`; `fixed: true` = a shipped number kept as tuning but no longer in the debug panel |
| `gameplay/` | on-field rules and controls: passing, catching, tackling, blocking, defense controls, kickoffs and punts, difficulty, Realism, AI; `replays.js` = when an instant replay plays; `play-stats.js` = which player gets the yards after a live play (sacks); `kneel.js` = a kneeling QB is a ball down, not a sack; `timeouts.js` = clock runoff after a kneel that a timeout stops, CPU timeouts; `exhibition-sides.js` = which exhibition team is human or CPU; `match-end.js` = full time |
| `dynasty/` | rosters, recruiting, schedules, D2, coaches and job ladder, morale, dynasty balance, team menus; `box-score.js` = the one owner of player stats for simulated games (CPU schools and your Quick Sim); `save-fields.js` = extra values in a save file; `fixture-rewards.js` = bowl/title rewards for Quick-Simmed games; `playoff-core.js` / `playoff-format.js` = playoff size; `job-security.js` = hot seat and firing; `dilemmas.js` = the dilemma cards (pregame, incident chain, postmatch interview, coach decisions); `morale-roles.js` = morale on 24-man rosters; `staff-traits.js` = coordinator traits no other file owns (Fan Favorite) |
| `career/` | public offline player careers from high school through college and the pros. Teleport and test tools require debug |
| `gameday/` | weather, night games, Stadium Pulse, crowd, exhibition stadium |
| `menus/` | Options pages (GAME DAY), credits, save slots, ad patch, the home screen; `messages.js` = the pop-up message box (reword through `message.text`); `office-buttons.js` / `hub-buttons.js` / `league-buttons.js` = buttons added to native screens; `menu-touch.js` = which native menu button a tap lands on; `scoreboard.js` = the score box (post-match, hub, exhibition result) fitting mod ratings and long abbreviations; `ui-kit.js` = the one owner of the HTML look (the game's squircle buttons, frames, list rows, tiles, cards); `team-picker.js` = the Exhibition-style school picker every HTML screen uses instead of a dropdown; `how-to-play.js` = the HOW TO PLAY page (`RBC27HowTo.open(topic)`), whose control lines must follow the owner files; `title-screen.js` = the title screen before the game starts (TAP TO START, Discord, GET THE APP with per-device app downloads), which holds startup through `RBC27SupportReady` |
| `tools/` | the debug panel: shows and edits knobs, hosts no gameplay |
| `platform/` | crash report, Android frame pacing, Perf Mode (render resolution); `startup.js` = launch (`s_startup`, `s_load_options`): act at launch through `startup.before`, `options.loaded`, `startup.after` |

Data files the compiled game reads by path (team lists, rosters, schedules)
stay in `html5game/v2/`. Online play lives in `online/`.

Adding a feature: put it in its area folder, add its `<script>` tag in
`index.html`, declare its debug knobs with `RBC27.knobs(section, [...])`, and
check `RBC27.online()` if it should not run in Head to Head. A new HTML
screen is drawn on the `ui-kit.js` stage (`rbc-ui-screen` > `rbc-ui-stage`,
480 x 270 game px, placed with `RBC27UI.at()`) in the game's own grammar:
only pressable things look like buttons (`rbc-ui-btn`), information sits in
titled frames (`rbc-ui-frame`), lists are plain rows (`rbc-ui-row`) in one
frame, states are `rbc-ui-sel` (grey tab), `rbc-ui-pick` (gold choice),
`rbc-ui-off` (disabled). No browser dropdowns: short choices cycle on a
button, schools come from `RBC27TeamPicker.open()`. See the header of
`menus/ui-kit.js` for the full list. Change an owned
rule (for example catching) through its modifiers, not by wrapping it again.
If a different rule has to run at the same engine moment as an owned script
(kickoff.js's out-of-bounds fix inside `s_start_replay`), register your
wrapper with `RBC27.layer(script, id, inner)` right after installing it:
`tools/fingerprint.cjs` fails on any unregistered wrapper of an owned script.
To act when a played match ends, add a listener with
`RBC27.matchEnd.listen(id, {before, after})` (`gameplay/match-end.js` owns
`s_end_match`). To act at the dynasty week rollover, use
`RBC27.week.listen(id, {before, after})` (`dynasty/week-events.js` owns
`s_do_next_week`); to add a button to the League screen, use
`RBC27.leagueButtons.add(id, {...})` (`menus/league-buttons.js` owns
`s_rm_league_co_init`). To keep a value in each dynasty save file, register it with
`RBC27.saveFields.add(id, {save, load, fresh})` (`dynasty/save-fields.js` owns the
save file's extra keys, `s_loadgame` and `s_create_new_save`; `RBC27.saveFields.writeNow(fn)` writes a
menu change into the current save right away). AUTO RECRUIT and TEAM COLORS are per-save
settings this way (`menus/settings.js`). Player awards (Heisman, position leaders) come from
`RBC27Awards` (`dynasty/awards.js`).
