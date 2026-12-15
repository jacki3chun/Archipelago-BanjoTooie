# Archipelago Banjo-Tooie (US-Only) | 4.13.2
Banjo Tooie for Archipelago 

## About this fork

This is a fork of [jjjj12212/Archipelago-BanjoTooie](https://github.com/jjjj12212/Archipelago-BanjoTooie)
for [Banjo-Tooie: Recompiled](https://github.com/jacki3chun/BanjoTooieRecompiled), a PC port of the
game that connects to Archipelago by itself, with no patched ROM, emulator or separate client. It
keeps the original's logic, locations and items, and refuses at generation what the port doesn't
handle yet (with the reason).

Its game is **"Banjo-Tooie Recompiled"**, in `worlds/banjo_tooie_recomp`
(`banjo_tooie_recomp.apworld`): separate from the original "Banjo-Tooie", so both can be installed,
and a seed made for one can't be played with the other. Yamls say `game: Banjo-Tooie Recompiled`.

**Status: release candidate (0.1.0).** How to play is in the
[port's README](https://github.com/jacki3chun/BanjoTooieRecompiled#playing-with-archipelago); the
apworld is attached to the port's releases. Not yet supported: `extra_cheats`, and traps other than
Golden Egg traps.

Everything below this section describes the original apworld, which uses a patched ROM and an
emulator; its BizHawk client isn't offered in the launcher here. Credit for it goes to the
contributors listed at the end.

## AI disclosure

Our changes in this fork are made with generative AI. Most of their code and documentation is
written by Claude, an AI model made by Anthropic, under the maintainer's direction, and is tested
by playing them. The same applies to the Archipelago support in the
[port fork](https://github.com/jacki3chun/BanjoTooieRecompiled). Commits written with AI carry a
`Co-Authored-By: Claude` line.

This is an independent project. It is not affiliated with or endorsed by the authors of the
original apworld, or by the Archipelago, Banjo: Recompiled or N64 Recompiled teams. Some of those
projects don't accept AI-generated contributions, and we respect that:

- We don't intend to merge any of our code into the original projects, and we won't open pull
  requests to them.
- Please don't report problems with this fork to those teams. Open an issue
  [here](https://github.com/jacki3chun/Archipelago-BanjoTooie/issues) instead.

# Current Implementation
## Randomized Collectibles
- Jiggies*
- Notes
- Empty Honeycombs
- Cheato Pages
- Jinjos
- Glowbos
- Moves from Jamjars, Roysten & Amaze-O-Gaze
- Doubloons
- Treble Clef
- Train Switches
- Chuffy
- Cheato Cheats
- Honey B Health Upgrades
- Moves from Banjo-Kazooie
- T-Rex Roar
- Nests
- Traps
- Isle O' Hag Silos
- Warp Pads
- Big Top Tickets
- Targitzan's Green Relics
- CCL Beans

\*: Jiggies are the only collectibles that are forced to be randomized.

## Goals
- Beating Hag-1
- Winning Mini-games
- Defeating World Bosses
- Completing Jinjo Families: Once you have saved enough jinjo families, party at Bottles' House
- <b>Wonderwing Challenge!</b>: Collect all 32 Mumbo Tokens from Jinjo families, mini-games, and World bosses, then beat Hag-1.
- Mumbo Token Hunt: Collect up to 100 tokens, then party at Bottles' House.

## Progressive Abilities
- Eggs (Blue -> Fire -> Grenade -> Ice -> Clockworks)
- Beak Buster (Beak Buster -> Bill Drill)
- Water Training (Dive -> Faster Swimming -> Double Air)
- Adv. Water Training (Dive -> Sub Aqua Aiming -> Talon Torpedo -> Double Air -> Faster Swimming)
- Shoes (Stilt Stride -> Turbo Trainers -> Springy Step Shoes -> Claw Clamber Boots)
- Breegull Bash (Ground Rat-a-tat Rap -> Breegull Bash)
- Flight (Flight Pad -> Beak Bomb -> Airborne Egg Aim)
- Egg Aim (Third Person Egg Shooting -> Egg Aim)
- Adv. Egg Aiming (Third Person Egg Shooting -> Amaze-O-Gaze -> Egg Aim -> Breegull Blaster)

## Controller Shortcuts
 - Dpad up: Banjo Tiptoes
 - Dpad left: Instant Transformation (if hut/skull is tagged and received appropriate item)
 - Dpad right + L: Super Banjo
 - Dpad left + L: Aim Assist (if you have the appropriate item)
 - L + Start: Smooth Banjo (increases in-game fps)

## Quality of life / Additional Features
- Instant Transformations
- Replace Notes with Bassclefs (10) or additional Trebleclefs
- Backdoors (transition to other level requires less items)
- Open Hag-1 (doesn't require 70 jiggies to open)
- Skip Jiggywiggy puzzles to open levels
- Auto skip dialogs and cutscenes
- Skippable Tower of Tragedy
- Prison code door is always open
- Skip rounds of the longer minigames
- Skip Klungo 1 & 2
- Death Link
- Tag Link
- Random level Order (requires some items randomized and puzzle skips)
- Random level Entrances
- Random Boss Entrances
- Change how Eggs works (YAML Option)
- Different Logic types for different skill levels
- Customizable world requirements
- Console support (Everdrive with USB support + Expansion Pak required)
- Signpost Hints

# How to install
Go to worlds/banjo_tooie/docs/setup_en.md for detailed instructions how to setup this APWorld.

# Future goals for this project
- Make this project a official release for Archipelago 

# Contributors
 - @g0goTAS (g0goTBC) - Logic Programmer
 - @oohnahleevay Unalive - Coder
 - @fhnnhf - Coder
 - @Auztin - Rom Wizard
 - GDO - Tester
 - @Cyb3RGER - AP Launcher
 - Beebaleen - Previous Doc Maintainer
 - UmedMuzl (Umed) - Emuloader Support

# Shoutouts
Huge thank you for the following individuals / teams. Without them, this project would not have gotten this far:
 -  OktoRose
 - <a href='https://github.com/Isotarge/ScriptHawk'>ScriptHawk</a>
 - @Icebound777
 - Banjo-Tooie AP Community
 - **Of course, the people who brought Banjo Kazooie to the world**
    - Rareware
