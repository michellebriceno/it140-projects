# Module Six Milestone Software Development Worksheet

* **Course**: IT 140 - Introduction to Scripting
* **Activity**: Module Six Milestone
* **Program**: Simplified Movement Prototype
* **Purpose**: Optional working notes for the M6 Construct + Test checkpoint

> [!NOTE]
> This worksheet is not a graded deliverable unless your instructor specifically
> asks for it. The graded milestone work belongs in `move_between_rooms.py`.

## How to Use This Worksheet

Keep answers brief. Use it to translate the current milestone requirements and
your Project One movement design into a small implementation plan.

## 1. Scope Check

### Where to Look

* Module Six Milestone Guidelines and Rubric
* Milestone Simplified Text Game Flowchart/supporting materials
* `../design/move.pseudo`
* `../analysis/text_based_game_srs.md`, Section 2

### Prompt

In your own words, what does the simplified milestone need to accomplish?
Need to be able to navigate within the rooms and exit when wanting to exit.

**Your notes:**

TODO: Summarize the milestone purpose without describing the full Project Two
game.
Kitty the cat needs to collect items by navigating through
the home without getting cought.

### Reduced-Scope Checkpoint

[*] I understand that the milestone uses the provided three-room dictionary.
[*] I understand that the milestone includes movement and `exit`.
[*] I understand that items, inventory, villain, and final win/loss behavior
  are deferred to Project Two.

## 2. Understand the Provided Dictionary

### Prompt

Trace the room connections before coding.

| Current room | Valid direction | Destination |
| --- | --- | --- |
| Backyard | east | bedroom number 2 |
| Backyard | south | bedroom |
| Backyard | west | kitchen |
| Backyard | south | livingroom |
| Backyard | TODO | TODO |
| office | south | bedroom number 2 |
| bedroom | north | Backyard |
| bedroom | west | livingroom |
| bedroom number 2 | north | office |
| bedroom number 2 | west | Backyard |
| bedroom number 2 | south | bedroom |
| livingroom | north | Backyard |
| livingroom | east | bedroom |
| livingroom | west | meditation room |
| bathroom | south | kitchen |
| kitchen | south | meditation room |
| kitchen | east | Backyard |


What should happen if a requested direction is not listed for the current room?

**Your notes:**

TODO: Describe the required validation behavior in your own words.
      Each room should be able to go back and fourth.

## 3. Input, Process, Output

### Input

TODO: What command does the player provide, and what values/categories must the
program recognize?
The player enters a text command during each turn.
Move commands: go north, go south, go east, or go west.
Exit command: exit to leave the game.
Invalid input: Anything else, or a direction not available in the current room.

### Process

TODO: What decisions and state updates occur after the command is entered?


### Output

TODO: What information must the player see during normal and invalid input?

## 4. Gameplay Loop Plan

### Prompt

Describe one iteration of the loop.

1. Show the player which room they are
2. Ask the player to enter a command
3. Check if the command is "exit" (set current_room = "exit")
4. Repeat the loop while current_room != "exit"

What condition causes the loop to stop?

**Your notes:**

TODO

## 5. Branch Plan

Complete the behavior table without writing the full Python solution here.

| Command category | Expected behavior |
| --- | --- |
| Valid movement | TODO |
| `exit` | TODO |
| Invalid input | TODO |

## 6. Incremental Construction Check

* [ ] I can display the current room.
* [ ] I can obtain one command.
* [ ] I can recognize a valid movement command.
* [ ] I can update the current room after a valid move.
* [ ] I can recognize `exit`.
* [ ] I can reject invalid input.
* [ ] I can repeat until the exit condition is reached.

## 7. Test and Debug Notes

| Case | Expected result | Actual result | Pass? |
| --- | --- | --- | :---: |
| Valid move | TODO | TODO | TODO |
| Different valid move | TODO | TODO | TODO |
| Invalid direction | TODO | TODO | TODO |
| Invalid command | TODO | TODO | TODO |
| Exit | TODO | TODO | TODO |

**Debugging note:**

TODO: Record one defect and correction, or write `No changes needed`.

## 8. Project Two Handoff

What did you learn from this prototype that should carry into Project Two?

**Your notes:**

TODO: Record one or two useful implementation/debugging lessons.

What milestone-only behavior must **not** become the final design?

**Your notes:**

TODO: Identify the sample-world and ending differences you must revisit in M7.
