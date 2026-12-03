import os
import json
import time
import sys
import questionary
from questionary import Choice
import pygame
from rich.console import Console
from rich.panel import Panel
from rich.align import Align

console = Console()

def resource_path(relative_path):
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

ambition = 0  # character traits and influence on game
caution = 0
confidence = 0
andrea_trust = 0  # character relationships and influence
gabriele_trust = 0
lucia_trust = 0
beatrice_interest = 0
suspicion = 0

man_noticed_you = False
noticed_ring = False
lucia_knows_about_stranger = False
lucia_listening = False
told_beatrice = False
beatrice_door_open = False
andrea_confided = False
promised_andrea = False
holds_drawing = False
burned_evidence = False
drawing_style = ""
warned_person = ""
ending = ""

pygame.mixer.init()
current_track = ""


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def type_text(text, style="", delay=0.08):
    for char in text:
        console.print(char, style=style, end="")
        time.sleep(delay)
    console.print()


def dialogue(character, text):
    console.print(f"[bold]{character}:[/bold] ", end="")
    type_text(text, style="bold")
    console.print()


def narration(text):
    console.print(f"[italic dim]{text}[/italic dim]")
    if len(text) > 60:
        time.sleep(2.8)
    else:
        time.sleep(2.0)


def show_choice(prompt, options):
    return questionary.select(prompt, options).ask()


def memory_note(character, duration=2.0):
    note = f" ◈ {character} will remember this."
    console.print(f"[italic #C98278]{note}[/italic #C98278]", end="")
    time.sleep(duration)
    console.print()


def memory_callback(character, duration=2.0):
    note = f" ◈ {character} remembered."
    console.print(f"[italic #8FAF9D]{note}[/italic #8FAF9D]", end="")
    time.sleep(duration)
    console.print()


def switch_music(track, volume=0.2, fade_ms=1000):
    global current_track
    if current_track == track:
        return
    if pygame.mixer.music.get_busy():
        pygame.mixer.music.fadeout(fade_ms)
    pygame.mixer.music.load(resource_path(track))
    pygame.mixer.music.set_volume(volume)
    pygame.mixer.music.play(-1)
    current_track = track


achievements = {
    "face_of_your_own": {
        "title": "A Face of Your Own",
        "description": "Chose to draw an unconventional Madonna for Beatrice rather than following tradition.",
        "unlocked": False,
    },
    "sharp_eyes": {
        "title": "Sharp Eyes",
        "description": "Noticed the ring on the stranger's hand.",
        "unlocked": False,
    },
    "friends_burden": {
        "title": "A Friend's Burden",
        "description": "Agreed to safeguard Gabriele's drawing.",
        "unlocked": False,
    },
    "quiet_ears": {
        "title": "Quiet Ears",
        "description": "Convinced Lucia to listen.",
        "unlocked": False,
    },
    "open_hand": {
        "title": "Open Hand",
        "description": "Confided everything about Gabriele's stranger and the cathedral studies to Madonna Beatrice.",
        "unlocked": False,
    },
    "mans_word": {
        "title": "A Man's Word",
        "description": "Promised Master Andrea never to reveal that he sent the stranger to Gabriele.",
        "unlocked": False,
    },
    "twelve_paces": {
        "title": "Twelve Paces",
        "description": "Observed and memorised the exact distances Gabriele paced out near the choir rail.",
        "unlocked": False,
    },
}

ENDINGS_SAVE_FILE = "endings_unlocked.json"

endings = {
    "safe_hands": {
        "title": "Safe Hands",
        "unlocked": False,
    },
    "patrons_man": {
        "title": "The Patron's Man",
        "unlocked": False,
    },
    "loyal_friend": {
        "title": "The Loyal Friend",
        "unlocked": False,
    },
    "her_own_master": {
        "title": "Her Own Master",
        "unlocked": False,
    },
}

try:
    if os.path.exists(ENDINGS_SAVE_FILE):
        with open(ENDINGS_SAVE_FILE, "r", encoding="utf-8") as f:
            saved_endings = json.load(f)
            for key in saved_endings:
                if key in endings:
                    endings[key]["unlocked"] = True
except (OSError, ValueError):
    pass


def record_ending(ending_id):
    if ending_id in endings:
        endings[ending_id]["unlocked"] = True
        try:
            unlocked_keys = [k for k, v in endings.items() if v["unlocked"]]
            with open(ENDINGS_SAVE_FILE, "w", encoding="utf-8") as f:
                json.dump(unlocked_keys, f)
        except OSError:
            pass


def unlock_achievement(achievement_id, duration=2.3):
    if achievements[achievement_id]["unlocked"] == False:
        achievements[achievement_id]["unlocked"] = True

        title = achievements[achievement_id]["title"]
        description = achievements[achievement_id]["description"]

        console.print()
        console.print("[bold #D6AD60]✦ ACHIEVEMENT UNLOCKED ✦[/bold #D6AD60]")
        console.print(f"[italic #E2C58D]{title}[/italic #E2C58D]")
        console.print(f"[#E2C58D]{description}[/#E2C58D]")
        time.sleep(duration)
        console.print()


def show_ending(title, subtitle, summary):
    time.sleep(1.0)
    clear()
    time.sleep(0.5)
    card = (
        f"[bold #8796B8]✦ ENDING UNLOCKED ✦[/bold #8796B8]\n\n"
        f"[bold #D8D2E8]{title.upper()}[/bold #D8D2E8]\n"
        f"[italic #A99ABF]{subtitle}[/italic #A99ABF]\n\n"
        f"{summary}\n\n"
        f"[dim][ Press ENTER to Continue ][/dim]"
    )
    console.print(Panel(Align.center(card), border_style="#8796B8", padding=(1, 4)))
    input()
    clear()


clear()
title_card = (
    "\n          𝕿𝖍𝖊 𝕻𝖆𝖎𝖓𝖙𝖊𝖉 𝕿𝖗𝖆𝖎𝖙𝖔𝖗𝖘  \n"
    "──────────────────────────────────────\n"
    "        [dim][ Press ENTER to Start ][/dim]\n"
)
console.print(Align.center(title_card))
switch_music("Theme.mp3", volume=0.3)
input()
clear()
switch_music("The Workshop.mp3", volume=0.15)

console.print("\n[bold]Chapter I - The Commission[/bold]")
console.print("Florence 12 April 1478")
console.print("[bold]Scene I - The Workshop[/bold]")
time.sleep(0.7)

narration(
    "\nMorning light enters Master Andrea's workshop. "
    "Tommaso is preparing a wooden panel while Andrea "
    "inspects his work."
)

dialogue("ANDREA", "You're pressing too hard. Be patient, Tommaso.")
dialogue("TOMMASO", "I thought you wanted it finished today.")
dialogue("ANDREA", "Finished, yes. Ruined, no.")
narration("Andrea examines the panel.")
dialogue("ANDREA", "Your father was better at this. He understood the value of patience.")
narration("A knock interrupts them. A well-dressed woman enters.")
dialogue("ANDREA", "Madonna Beatrice, what a pleasure!")
dialogue("BEATRICE", "Master Andrea, I need a painting for my household chapel. A Madonna and Child, can you undertake it?")
dialogue("ANDREA", "Of course.")
narration("Beatrice notices Tommaso.")
dialogue("BEATRICE", "And who is this?")
dialogue("ANDREA", "My apprentice, Tommaso.")
dialogue("BEATRICE", "How long have you been learning?")
dialogue("TOMMASO", "Nine years, Madonna.")
dialogue("BEATRICE", "Then I shall see what you can do.")
answer = show_choice(
    "Madonna Beatrice is watching closely. How do you respond?",
    [
        questionary.Choice(
            title="I still have much to learn, Madonna. My master has taught me well.",
            value="humble"
        ),
        questionary.Choice(
            title="I have some of my own studies, if you'd care to see them.",
            value="ambitious"
        ),
        questionary.Choice(
            title=[("italic fg:#888888", "Tommaso looks towards Andrea, waiting for his approval.")],
            value="shy"
        )
    ]
)

if answer == "humble":
    dialogue("BEATRICE", "Modesty is a virtue. Though I hope you have something more than modesty to offer.")
    caution += 1
    andrea_trust += 1
    beatrice_interest += 1

elif answer == "ambitious":
    dialogue("BEATRICE", "Good. I appreciate a young man who takes pride in his work.")
    ambition += 1
    confidence += 1
    andrea_trust -= 1
    beatrice_interest += 2
    narration("Andrea scowls at Tommaso")

elif answer == "shy":
    caution += 1
    andrea_trust += 2
    dialogue("ANDREA", "He has some promising studies, Madonna. Though he still has much to learn.")
    narration("Beatrice nods, apparently satisfied.")
time.sleep(0.7)
clear()
console.print("[bold]Scene II - The Yard[/bold]")
narration("Late afternoon. In the small yard behind the workshop, Gabriele grinds azurite against a stone slab.")
dialogue("GABRIELE", "So, Madonna Beatrice was watching you rather closely.")
dialogue("TOMMASO", "She was watching the painting.")
dialogue("GABRIELE", "Naturally, and Andrea looked delighted.")
dialogue("TOMMASO", "Andrea rarely looks delighted.")
dialogue("GABRIELE", "Not when you're involved anyway.")
narration("Gabriele laughs and returns to grinding the pigment.")
narration("Tommaso notices a new leather purse hanging from his belt.")
dialogue("TOMMASO", "That's new.")
dialogue("GABRIELE", "What is?")
dialogue("TOMMASO", "The purse.")
dialogue("GABRIELE", "Ah. A little work on the side. Nothing extraordinary.")
dialogue("TOMMASO", "What kind of work?")
dialogue("GABRIELE", "A drawing for a gentleman's man. He needed a quick hand, and I needed the money.")
narration("He pats the purse.")
dialogue("GABRIELE", "Four florins. Not bad for an afternoon, eh?")
answer = show_choice(
    "How do you respond?",
    [
        Choice(
            title="A gentleman's man? Who was he?",
            value="cautious"
        ),
        Choice(
            title="Good. You deserve some luck for once.",
            value="encouraging"
        ),
        Choice(
            title="Four florins? You're becoming a wealthy man.",
            value="confident"
        )
    ]
)
if answer == "cautious":
    dialogue("GABRIELE", "Must I know a man's entire family before accepting his money?")
    dialogue("TOMMASO", "I was only asking.")
    narration("Gabriele returns to his work, a little less cheerful than before.")
    caution += 1
    gabriele_trust -= 1
elif answer == "encouraging":
    dialogue("GABRIELE", "Finally, someone who appreciates honest work.")
    dialogue("TOMMASO", "I wouldn't go that far.")
    dialogue("GABRIELE", "Careful. I might start charging you for compliments.")
    narration("He knocks his shoulder against Tommaso's.")
    gabriele_trust += 1
elif answer == "confident":
    dialogue("GABRIELE", "Wealthy? Give me another four and perhaps I'll consider it.")
    narration("He laughs and puts the purse away.")
    dialogue("GABRIELE", "One day, Tommaso. One day I'll have a workshop of my own.")
    confidence += 1

time.sleep(0.7)
clear()
switch_music("Lucia.mp3", volume=0.5)
console.print("[bold]Scene III - Two Rooms Near Santa Croce[/bold]")
narration("The rooms Tommaso shares with his sister are modest, two chairs, a table, and a narrow bed.")
narration("Lucia sits by the window, mending a sleeve.")
dialogue("LUCIA", "You're late.")
dialogue("TOMMASO", "Andrea kept us working.")
dialogue("LUCIA", "Andrea always keeps you working.")
narration("She puts the needle down.")
dialogue("LUCIA", "I heard Madonna Beatrice visited the workshop today. Did you manage to impress her?")
dialogue("TOMMASO", "I don't know.")
dialogue("LUCIA", "You never know anything.")
narration("She smiles and returns to her sewing.")
dialogue("LUCIA", "The house where I work has been busy. More visitors than usual. The steward has been running about all day, and apparently the master has been entertaining some important guests.")
dialogue("TOMMASO", "Important people?")
dialogue("LUCIA", "Wealthy people, at least. That's usually close enough.")
dialogue("TOMMASO", "Who was visiting?")
dialogue("LUCIA", "I don't concern myself with names. I have enough work as it is.")
narration("She pauses again.")
dialogue("LUCIA", "Besides, I hear enough about the Medici and the Pazzi without ever meeting either family. The servants seem to have an opinion about everything.")
dialogue("TOMMASO", "Best not to get involved with such people.")
dialogue("LUCIA", "I sew their clothes. I hardly think that makes me involved.")
answer = show_choice(
    "What do you tell her?",
    [
        Choice(
            title="You should find another household. I don't trust those people.",
            value="precautious"
        ),
        Choice(
            title="I suppose you hear more than you let on.",
            value="friendly"
        ),
        Choice(
            title="Their quarrels are none of our concern. We have enough to worry about.",
            value="cautious"
        )
    ]
)

if answer == "precautious":
    narration("Lucia puts the sleeve down.")
    dialogue("LUCIA", "And where would you have me work instead?")
    dialogue("TOMMASO", "I'll find something.")
    dialogue("LUCIA", "Sure, you'd do. I can look after myself, you know?")
    narration("She picks up the needle again, somewhat irritated.")
    caution += 1
    lucia_trust -= 1

elif answer == "friendly":
    dialogue("LUCIA", "Perhaps. People talk rather freely when they think nobody is listening.")
    dialogue("TOMMASO", "And you listen?")
    dialogue("LUCIA", "Someone has to. You certainly don't say much.")
    narration("She laughs softly.")
    lucia_trust += 1
elif answer == "cautious":
    dialogue("LUCIA", "Perhaps you're right.")
    narration("She returns to her sewing.")
    caution += 1
time.sleep(0.7)
clear()
console.print("[bold]The next day[/bold]")
switch_music("The Workshop.mp3")
narration("The following morning, Tommaso arrives at the workshop to find Andrea reading a letter.")
dialogue("ANDREA", "Madonna Beatrice has sent word. She wishes you to return to her house on the fourteenth. Apparently, she has another task for you.")
dialogue("TOMMASO", "Has she said what it is?")
dialogue("ANDREA", "No.")
narration("Andrea folds the letter and puts it away. He returns to his painting.")
time.sleep(0.7)
narration("Tommaso looks towards the unfinished panel.")
dialogue("TOMMASO", "Two days then.")
console.print("[bold]End of Chapter I[/bold]")
time.sleep(0.7)
clear()
time.sleep(0.3)
switch_music("Beatrice.mp3")
console.print("[bold]Chapter II - The Drawing[/bold]")
console.print("Florence 14 April 1478")
console.print("[bold]Scene I - The Chapel[/bold]")
time.sleep(0.7)
narration("Tommaso arrives at Beatrice's house. The steward leads him through into a chapel.")
dialogue("TOMMASO", "Madonna Beatrice, you asked for me?")
dialogue("BEATRICE", "I did. Come look at this.")
narration("She gestures towards a painting near the altar.")
narration("It depicts the Madonna holding the infant Christ. The figures are beautifully arranged, though their expressions are somewhat lifeless.")
dialogue("BEATRICE", "What do you think?")
narration("Tommaso studies it carefully.")
dialogue("TOMMASO", "It's very well executed.")
dialogue("BEATRICE", "That's not quite what I asked.")
dialogue("TOMMASO", "The figures seem distant. As if they're looking at something beyond us.")
dialogue("BEATRICE", "Interesting, you noticed.")
narration("She approaches the table and takes a sheet of parchment.")
dialogue("BEATRICE", "I have commissioned your master to paint something similar. A Madonna and Child for this chapel. But I wonder whether there is room for something a little different.")
narration("She hands him the parchment.")
dialogue("BEATRICE", "Draw me a face. Not a finished painting. Just something of your own.")
answer = show_choice(
    "What do you draw?",
    [
        Choice(
            title=[("italic fg:#888888", "A serene Madonna, much like the one in the painting.")],
            value="serene"
        ),
        Choice(
            title=[("italic fg:#888888", "A Madonna with a more human expression, gentle but weary.")],
            value="weary"
        ),
        Choice(
            title=[("italic fg:#888888", "A Madonna whose gaze is directed towards the viewer, almost challenging them.")],
            value="challenging"
        )
    ]
)
if answer == "serene":
    narration("Tommaso draws carefully, paying attention to proportion and expression.")
    dialogue("BEATRICE", "A familiar choice.")
    dialogue("TOMMASO", "I thought it appropriate for a chapel.")
    caution += 1
    andrea_trust += 1
    drawing_style = "serene"

elif answer == "weary":
    narration("Tommaso takes his time, leaving the imperfections in the face.")
    dialogue("BEATRICE", "She looks almost as though she has lived a life.")
    dialogue("TOMMASO", "Perhaps that is what makes her worth looking at.")
    narration("Beatrice studies the drawing for a moment before placing it beside her.")
    memory_note("Beatrice")
    confidence += 1
    beatrice_interest += 1
    drawing_style = "weary"

elif answer == "challenging":
    narration("The drawing is unconventional. Her expression is neither entirely peaceful nor sorrowful.")
    unlock_achievement("face_of_your_own")
    dialogue("BEATRICE", "You have given her quite a commanding presence.")
    dialogue("TOMMASO", "I thought she ought to be more than an ornament.")
    dialogue("BEATRICE", "I see.")
    memory_note("Beatrice")
    ambition += 1
    beatrice_interest += 1
    drawing_style = "challenging"

dialogue("BEATRICE", "Your master has a good eye. Though I suspect you have one of your own.")
narration("She walks towards the chapel entrance.")
dialogue("BEATRICE", "That will be all for today. Tell Andrea I shall expect the panel soon.")
switch_music("The Workshop.mp3")
console.print("[bold]Scene II - The Commission[/bold]")
narration("Late afternoon. The workshop is unusually quiet.")
dialogue("ANDREA", "How was Madonna Beatrice?")
dialogue("TOMMASO", "She asked me to draw something.")
dialogue("ANDREA", "And what did you draw?")
dialogue("TOMMASO", "A face.")
dialogue("ANDREA", "That much I gathered. Did she mention anything about the commission?")
dialogue("TOMMASO", "She expects the panel soon.")
dialogue("ANDREA", "Then we had better not disappoint her.")
narration("He speaks again.")
dialogue("ANDREA", "There is something you ought to understand. A patron may admire your work today and forget your name tomorrow. Do not mistake their attention for friendship.")
answer = show_choice(
    "How do you respond?",
    [
        Choice(
            title="I understand, Master. I have much to learn.",
            value="humble"
        ),
        Choice(
            title="Perhaps. But without patrons, there would be little work for painters.",
            value="ambitious"
        ),
        Choice(
            title="I thought you wanted me to make something of myself.",
            value="confidence"
        )
    ]
)
if answer == "humble":
    dialogue("ANDREA", "You do good to remember that. Now, prepare the pigments, we have work to do.")
    andrea_trust += 1
elif answer == "ambitious":
    dialogue("ANDREA", "You are not wrong. But there is a difference between earning a living and seeking approval.")
    narration("Andrea turns back to the panel.")
    ambition += 1
elif answer == "confidence":
    dialogue("ANDREA", "I do. But I would rather you became a good painter than a man who spends his life chasing the favour of others.")
    confidence += 1

narration("Suddenly, Gabriele enters carrying a rolled sheet of parchment.")
dialogue("GABRIELE", "Well, I've had a productive afternoon.")
dialogue("ANDREA", "Have you? Then perhaps you can be productive enough to finish grinding that pigment.")
dialogue("GABRIELE", "Always a pleasure, Master.")
narration("Gabriele places the parchment on the bench and begins unrolling it.")
dialogue("TOMMASO", "Another commission?")
dialogue("GABRIELE", "Something of the sort.")
dialogue("ANDREA", "What is this?")
dialogue("GABRIELE", "A study of the cathedral. A man wanted it for a glass-painter.")
narration("The drawing shows the interior of Santa Maria del Fiore.")
dialogue("ANDREA", "Not bad. Though this arch is too narrow. You have mistaken the perspective.")
narration("Gabriele frowns.")
dialogue("GABRIELE", "I measured it twice.")
dialogue("ANDREA", "Then you measured it twice incorrectly.")
answer = show_choice(
    "You notice the disappointment in your friend's eyes.",
    [
        Choice(
            title=[("italic fg:#888888", "Defend Gabriele's artistic judgement.")],
            value="friendly"
        ),
        Choice(
            title=[("italic fg:#888888", "Agree with Andrea's criticism.")],
            value="critical"
        ),
        Choice(
            title=[("italic fg:#888888", "Stay silent and let Gabriele answer for himself.")],
            value="indifferent"
        )
    ]
)
if answer == "friendly":
    dialogue("TOMMASO", "I think Gabriele has captured the space rather well. The proportions aren't as far off as you suggest.")
    gabriele_trust += 1
    memory_note("Gabriele")
elif answer == "critical":
    dialogue("TOMMASO", "Master Andrea is right. The perspective does seem a little narrow.")
    gabriele_trust -= 1
    andrea_trust += 1
elif answer == "indifferent":
    dialogue("TOMMASO", "You should show it to the glass-painter before changing anything. He may see it differently.")
    caution += 1
dialogue("ANDREA", "Do not let a little money make you careless.")
dialogue("GABRIELE", "I wouldn't dream of it.")
narration("Tommaso notices that several small figures have been marked near the choir.")
dialogue("TOMMASO", "You went to the cathedral to draw this?")
dialogue("GABRIELE", "Naturally. Where else would I draw it?")
dialogue("TOMMASO", "And the man was satisfied?")
dialogue("GABRIELE", "Very. He even asked about the light during Mass. Apparently, it matters for the glass.")
narration("Gabriele puts the drawing away.")
dialogue("GABRIELE", "Anyway, four florins are four florins.")
console.print("[bold]Scene III - An Ordinary Evening[/bold]")
narration("Andrea extinguishes the candles while Tommaso gathers his things.")
narration("Gabriele is still at the bench, attempting to repair a damaged wooden frame.")
dialogue("GABRIELE", "Tommaso, wait! Tell me honestly, does this look crooked?")
dialogue("TOMMASO", "It does.")
dialogue("GABRIELE", "Wonderful. I was hoping you'd say that.")
narration("He puts down the drawing and stretches.")
dialogue("GABRIELE", "Come on. Let's get something to eat before the taverns fill up.")
answer = show_choice(
    "Gabriele is waiting for your answer. What do you do?",
    [
        Choice(
            title="All right. You can tell me more about that commission.",
            value="inquisitive"
        ),
        Choice(
            title="Perhaps tomorrow. I promised Lucia I'd be home early.",
            value="brotherly"
        ),
        Choice(
            title="You should be careful with these commissions. Not everyone deserves your trust.",
            value="aggressive"
        )
    ]
)
if answer == "inquisitive":
    dialogue("GABRIELE", "Still thinking about my four florins?")
    dialogue("TOMMASO", "I was curious.")
    dialogue("GABRIELE", "The man was polite enough. Needed a drawing, paid well. I see no reason to complain.")
    gabriele_trust += 1
elif answer == "brotherly":
    dialogue("GABRIELE", "Your sister keeps better hours than the rest of us.")
    dialogue("TOMMASO", "Someone has to.")
    dialogue("GABRIELE", "Very well. Another evening, then.")
    lucia_trust += 1
elif answer == "aggressive":
    dialogue("GABRIELE", "And here I thought you were the sensible one.")
    dialogue("TOMMASO", "I'm serious.")
    dialogue("GABRIELE", "So am I. I did a drawing, Tommaso. Nothing more.")
    caution += 1
    gabriele_trust -= 1

console.print("[bold]End of Chapter II[/bold]")
time.sleep(0.7)
clear()
time.sleep(0.3)
console.print("[bold]Chapter III - The Household[/bold]")
console.print("Florence 17 April 1478")
console.print("[bold]Scene I - The Loggia[/bold]")
narration("Gabriele is waiting outside the workshop when Tommaso steps out.")
dialogue("GABRIELE", "There you are. Come along.")
dialogue("TOMMASO", "Where?")
dialogue("GABRIELE", "Does it matter? I've been waiting for you.")
dialogue("TOMMASO", "Andrea expects us back.")
dialogue("GABRIELE", "Andrea always expects us back. Come, it's only a short walk.")
narration("Gabriele leads him through the busy streets, towards a quiet loggia. A man is waiting beneath its arches. His clothes are of good quality.")
dialogue("GABRIELE", "Messere, as promised. This is the drawing.")
narration("The man takes the parchment and carefully unrolls it. It depicts the interior of Santa Maria del Fiore, this time viewed from the choir.")
dialogue("MAN", "Very good.")
narration("He studies it for a moment longer.")
dialogue("MAN", "You have a good eye. Particularly for the arrangement of the figures.")
dialogue("GABRIELE", "I thought it important to show the scale of the building.")
dialogue("MAN", "Quite right. My master's glass-painter will appreciate the detail.")
dialogue("GABRIELE", "Will there be further work, then?")
dialogue("MAN", "Perhaps. There is always work for a capable hand.")
narration("He reaches into his purse and counts six florins into Gabriele's palm.")
dialogue("GABRIELE", "Six? Messer, this is more than we agreed.")
dialogue("MAN", "You have done good work. Consider it an advance on what may follow.")
narration("The man rolls the parchment and returns it to Gabriele.")
dialogue("MAN", "And this is your friend?")
dialogue("GABRIELE", "Tommaso, we work together.")
narration("The man turns towards Tommaso.")
dialogue("MAN", "See that Gabriele comes to Mass on Sunday morning. A man who knows the cathedral so well ought to see it when it is full.")
answer = show_choice(
    "How do you respond to the man?",
    [
        Choice(
            title="Of course, Messere. I'll see that he comes.",
            value="agreeing"
        ),
        Choice(
            title="Why is it so important that he be there?",
            value="questioning"
        ),
        Choice(
            title=[("italic fg:#888888", "Say nothing. Observe the man carefully.")],
            value="silent"
        )
    ]
)
if answer == "agreeing":
    dialogue("MAN", "Very good. I shall look forward to it.")
elif answer == "questioning":
    narration("The man pauses. His eyes settle on Tommaso.")
    dialogue("MAN", "My master has taken an interest in the work. He would like to see the young man in the place he has drawn.")
    dialogue("TOMMASO", "I see.")
    dialogue("MAN", "Good day to you both.")
    narration("As the man walks away, Gabriele turns towards Tommaso.")
    dialogue("GABRIELE", "Must you question everyone? He's paying me, isn't he?")
    suspicion += 1
    man_noticed_you = True
elif answer == "silent":
    narration("Tommaso says nothing. Instead, he watches the stranger as he gathers the parchment.")
    narration("A ring is visible on his right hand, its stone turned towards his palm. The man closes his hand and puts the parchment away.")
    unlock_achievement("sharp_eyes")
    narration("The man nods before leaving.")
    dialogue("GABRIELE", "Well? What do you make of him?")
    dialogue("TOMMASO", "Nothing. I was merely looking.")
    dialogue("GABRIELE", "Then look at these instead.")
    narration("He raises the coins again, smiling.")
    suspicion += 1
    noticed_ring = True

narration("On their way back, Gabriele becomes quieter. He unrolls a second sheet of parchment.")
dialogue("GABRIELE", "Here. Could you keep this for me?")
dialogue("TOMMASO", "Another drawing?")
dialogue("GABRIELE", "An earlier study of the cathedral. Andrea wasn't particularly fond of it, as you might remember.")
narration("It's the drawing Gabriele had worked on before.")
dialogue("GABRIELE", "I might need it if the glass-painter asks for changes. And I would rather not leave it at home. My landlady has a habit of using old parchment to start her fire.")
narration("He hands Tommaso the parchment.")
answer = show_choice(
    "What do you do?",
    [
        Choice(
            title=[("italic fg:#888888", "Take the drawing and put it away safely.")],
            value="take it"
        ),
        Choice(
            title="Keep it yourself. I would rather not be responsible for it.",
            value="don't take it"
        )
    ]
)
if answer == "take it":
    dialogue("TOMMASO", "Very well. I'll keep it in the workshop.")
    dialogue("GABRIELE", "Thank you. I'll collect it when I need it.")
    holds_drawing = True
    gabriele_trust += 1
    unlock_achievement("friends_burden")
    memory_note("Gabriele")

elif answer == "don't take it":
    dialogue("GABRIELE", "Fine.")
    holds_drawing = False
    gabriele_trust -= 1
    memory_note("Gabriele")
time.sleep(0.7)
clear()
switch_music("Lucia.mp3", volume=0.5)
console.print("[bold]Scene II - Secrets[/bold]")
narration("The streets had begun to empty by the time Tommaso reached home.")
dialogue("LUCIA", "You're late.")
dialogue("TOMMASO", "The workshop kept me longer than expected.")
dialogue("LUCIA", "Does it ever do otherwise?")
narration("Tommaso sits down and puts his things on the table.")
dialogue("LUCIA", "Something happened?")
dialogue("TOMMASO", "Why do you ask?")
dialogue("LUCIA", "No reason, except for the fact that you've been staring at nothing for a minute.")
answer = show_choice(
    "Lucia is waiting for an answer. What do you tell her?",
    [
        Choice(
            title=[("italic fg:#888888", "Tell her about the stranger.")],
            value="open"
        ),
        Choice(
            title=[("italic fg:#888888", "Tell her only part of the story.")],
            value="partial"
        ),
        Choice(
            title=[("italic fg:#888888", "Dismiss her concerns.")],
            value="dismissive"
        )
    ]
)
if answer == "open":
    dialogue("TOMMASO", "There was a man today. He knew Gabriele's name. He asked me to make sure he attends Mass on Sunday.")
    dialogue("LUCIA", "And why would a stranger ask you to do that?")
    dialogue("TOMMASO", "I don't know. Gabriele seemed pleased enough with the arrangement.")
    dialogue("LUCIA", "Then perhaps you should ask yourself why he needed you to deliver the invitation. Be careful. People rarely involve others without reason.")
    lucia_trust += 1
    lucia_knows_about_stranger = True
elif answer == "partial":
    dialogue("TOMMASO", "Gabriele received a commission today. Six florins, for a drawing of the cathedral.")
    dialogue("LUCIA", "Six florins? That's a generous payment.")
    dialogue("TOMMASO", "More than he expected.")
    dialogue("LUCIA", "Then perhaps things are finally looking up for him.")
    narration("She smiles faintly before returning to her sewing.")
    dialogue("LUCIA", "Though I hope he knows what he's getting himself into.")
    caution += 1
elif answer == "dismissive":
    dialogue("TOMMASO", "Nothing worth troubling yourself over. It's been a long day.")
    dialogue("LUCIA", "You always say that.")
    dialogue("TOMMASO", "Say what?")
    dialogue("LUCIA", "That there's nothing worth discussing.")
    narration("She pulls the thread through the cloth and continues sewing.")
    dialogue("LUCIA", "Sometimes I wonder why I bother asking.")
    lucia_trust -= 1
    caution += 1
    memory_note("Lucia")
narration("Lucia draws the cloth closer and examines the seam.")
dialogue("LUCIA", "I shall have to finish this before tomorrow.")
dialogue("TOMMASO", "Another long day?")
dialogue("LUCIA", "It seems so. The household has been rather demanding lately.")
dialogue("TOMMASO", "Because of the visitors?")
dialogue("LUCIA", "Partly. There are new garments to mend, old ones to alter, and the steward seems to think everything must be done at once.")
dialogue("TOMMASO", "Do you know who these visitors are?")
dialogue("LUCIA", "No. And I have little reason to ask. They come, they eat, they talk, and we make certain they have clean clothes to wear.")
dialogue("TOMMASO", "You make it sound terribly important.")
dialogue("LUCIA", "To them, I suppose it is. One of them even asked for his cloak to be cut wider beneath the arm. For ease of kneeling, he claimed, though he spoke like a Roman soldier, not a man of prayer.")
answer = show_choice(
    "How do you respond?",
    [
        Choice(
            title="If you hear names or anything else unusual, tell me.",
            value="listening"
        ),
        Choice(
            title="Keep your head down, and stay out of their sight.",
            value="cautious"
        ),
        Choice(
            title="Important men always make a fuss over nothing. Leave them to it.",
            value="dismissive"
        )
    ]
)
if answer == "listening":
    dialogue("LUCIA", "You are asking me to spy.")
    dialogue("TOMMASO", "I am asking you to listen. You already do.")
    dialogue("LUCIA", "Hm, it's the first time you've asked me for something.")
    lucia_listening = True
    lucia_trust += 1
    unlock_achievement("quiet_ears")
    memory_note("Lucia")
elif answer == "cautious":
    dialogue("LUCIA", "That was already my intention. I do not need reminding.")
elif answer == "dismissive":
    dialogue("LUCIA", "Perhaps you are right.")
narration("She returns to her stitches.")
dialogue("LUCIA", "You should get some rest. Andrea will have you working before the bells.")
time.sleep(0.7)
clear()
switch_music("Beatrice.mp3")
console.print("[bold]Scene III - The Study[/bold]")
narration("The following morning, Andrea sends Tommaso to Madonna Beatrice's house carrying the full-scale cartoon for the Madonna panel.")
narration("This time, the steward leads him past the chapel into a quiet study lined with ledger books. Beatrice is writing, and does not look up until she has finished the line.")
dialogue("BEATRICE", "Put it by the window. Let me see what your master has made of my Madonna.")
narration("She rises and examines the drawing in silence.")
if drawing_style == "serene":
    dialogue("BEATRICE", "Proper. Tender. Everything a chapel expects. Much like your own study.")
elif drawing_style == "weary":
    dialogue("BEATRICE", "He has kept the grace, though he has smoothed away the weariness. Yours had more life in it.")
elif drawing_style == "challenging":
    dialogue("BEATRICE", "He has taken the defiance out of her eyes. I wonder whether he did so on his own, or out of habit.")
console.print()
dialogue("BEATRICE", "Now. Tell me about your friend.")
dialogue("TOMMASO", "Gabriele, Madonna?")
dialogue("BEATRICE", "The canons of Santa Maria del Fiore gossip worse than fishwives. One tells me a young draughtsman has been measuring the choir twice this week. A thorough boy, by all accounts.")
narration("She folds her hands neatly.")
dialogue("BEATRICE", "I like to know who is looking so closely at the places where I pray.")
answer = show_choice(
    "Beatrice waits for your answer. What do you tell her?",
    [
        Choice(
            title="He is a painter, Madonna. Painters measure everything.",
            value="protective"
        ),
        Choice(
            title=[("italic fg:#888888", "Tell her everything: the stranger, the six florins, and the cathedral studies.")],
            value="confess"
        ),
        Choice(
            title="You would have to ask Gabriele yourself, Madonna.",
            value="deflect"
        )
    ]
)
if answer == "protective":
    dialogue("BEATRICE", "So they do. Loyalty to a friend is an admirable thing, Tommaso, so long as it does not make you blind.")
    caution += 1
    beatrice_interest -= 1
elif answer == "confess":
    narration("Beatrice listens without interrupting. Her expression scarcely changes.")
    dialogue("BEATRICE", "Thank you. You are more observant than your master gives you credit for.")
    told_beatrice = True
    suspicion += 1
    beatrice_interest += 1
    unlock_achievement("open_hand")
    memory_note("Beatrice")
    if beatrice_interest >= 3:
        dialogue("BEATRICE", "I do not ask out of idle curiosity. If anything further troubles you in the days ahead, come to the side door and ask for my steward.")
        beatrice_door_open = True
    else:
        dialogue("BEATRICE", "That will be all. Tell Andrea I am satisfied with the cartoon.")
elif answer == "deflect":
    dialogue("BEATRICE", "Perhaps I shall. Though I suspect you already know more than you care to say.")
    caution += 1
time.sleep(0.7)
clear()
switch_music("The Workshop.mp3")
console.print("[bold]Scene IV - After Hours[/bold]")
narration("Dusk settles over the workshop. Gabriele has already left, and Andrea sits alone at the bench, trimming the bristles of a brush that scarcely needs it.")
if andrea_trust >= 3:
    dialogue("ANDREA", "Sit down, Tommaso.")
    narration("Andrea does not look up from the brush.")
    dialogue("ANDREA", "The man who has been paying Gabriele came to my door first, a fortnight ago. He wanted a quick hand for an architectural sketch. I was busy with the panel, so I pointed him towards the yard.")
    dialogue("TOMMASO", "You sent him to Gabriele.")
    dialogue("ANDREA", "I sent a man with coin to a boy who had none. It seemed a kindness at the time.")
    narration("He sets the knife down carefully.")
    dialogue("ANDREA", "Say nothing of it. I would rather it amounted to nothing.")
    andrea_confided = True
    answer = show_choice(
        "Andrea has told you something he did not have to. How do you respond?",
        [
            Choice(
                title="I will not say a word, Master.",
                value="promise"
            ),
            Choice(
                title="If something is wrong, Master, ought we not to tell someone?",
                value="question"
            )
        ]
    )
    if answer == "promise":
        dialogue("ANDREA", "Good lad. Now go home.")
        andrea_trust += 1
        caution += 1
        promised_andrea = True
        unlock_achievement("mans_word")
    elif answer == "question":
        dialogue("ANDREA", "Wrong? Tell whom, and what? That a boy drew a church for six florins? Go home, Tommaso.")
        confidence += 1
        andrea_trust -= 1
        suspicion += 1

elif andrea_trust <= 2:
    dialogue("ANDREA", "The gesso will not dry any faster for your staring at it. Go home, Tommaso.")
    narration("He does not mention Gabriele once.")
console.print()
narration("Outside, the streets are already busy with vendors selling olive branches for tomorrow's Palm Sunday procession. In a week, it will be Easter.")
console.print("[bold]End of Chapter III[/bold]")
time.sleep(0.7)
clear()
time.sleep(0.3)
console.print("[bold]Chapter IV - The Holy Week[/bold]")
console.print("Florence 22 April 1478")
console.print("[bold]Scene I - The Piazza[/bold]")
narration("Three days have passed since Palm Sunday. The workshop is quiet save for the scrape of Andrea's palette knife.")
dialogue("ANDREA", "Take the empty jars to the apothecary near the Piazza della Signoria, Tommaso. We need more linseed oil before the city shuts for Good Friday.")
dialogue("TOMMASO", "Yes, Master.")
narration("Outside, merchants sell salted fish and other provisions for Holy Week. Clerics pass through the streets on their way between the churches.")
narration("As Tommaso enters the piazza, a group of riders approaches the Palazzo Vecchio. They are accompanied by no armed guards.")
dialogue("BYSTANDER", "Look there! Lorenzo and his brother Giuliano. Walking the streets like ordinary citizens.")
narration("Lorenzo de' Medici greets a wool merchant. Beside him, Giuliano laughs at something his brother says.")
narration("Beneath the Loggia dei Lanzi, two men in crimson doublets watch them pass. Neither man bows. One is older, while the other appears considerably younger.")
dialogue("BYSTANDER", "Jacopo and Francesco de' Pazzi. Half the city knows they cannot stomach the Medici, nor can Pope Sixtus in Rome. Yet come Sunday, they will all kneel under the same dome for Easter Mass.")
narration("Tommaso watches the Pazzi turn away down a side street just as a young cardinal in scarlet robes emerges from the palace doors, surrounded by Roman attendants.")
answer = show_choice(
    "The crowd begins moving again. What occupies Tommaso's thoughts as he walks on?",
    [
        Choice(
            title="Notice how easily anyone could approach the Medici brothers when they go unguarded.",
            value="political"
        ),
        Choice(
            title="Keep to your errand, the quarrels of great houses are no concern of an apprentice.",
            value="practical"
        ),
        Choice(
            title="Watch the cardinal's retinue, Rome and Florence bring wealthy commissions wherever they meet.",
            value="ambitious"
        )
    ]
)
if answer == "political":
    suspicion += 1
    caution += 1
elif answer == "practical":
    narration("Men like the Medici and the Pazzi have traded insults for decades. None of it puts bread on a painter's table.")
    caution += 1
elif answer == "ambitious":
    narration("Even amidst old rivalries, a cardinal's visit means new chapels, new banners, and coin flowing into Florentine workshops.")
    ambition += 1
time.sleep(0.7)
clear()
console.print("[bold]Scene II — The Choir[/bold]")
narration("The following day, Maundy Thursday, bells ring across Florence.")
narration("Andrea sends Tommaso to Santa Maria del Fiore to deliver two jars of purified wax for the altar candles.")
narration("Inside the cathedral, the nave is crowded with people.")
narration("Up near the wooden stalls stands Gabriele, a piece of white chalk in one hand and a folded sheet of parchment in the other.")
narration("He is pacing the stone floor beneath the choir rail, counting steps.")
dialogue("TOMMASO", "Gabriele?")
narration("Gabriele starts, hastily tucking the chalk into his sleeve.")
dialogue("GABRIELE", "Tommaso! Keep your voice down. What are you doing here?")
dialogue("TOMMASO", "Delivering wax for Andrea. What are you doing? I thought your patron wanted drawings for a glass-painter.")
narration("Tommaso steps up beside him and looks out over the low marble rail.")
dialogue("GABRIELE", "The gentleman wanted to know how many people gather between the choir and the altar on a feast day. Something about how the crowd blocks the lower light.")
narration("His eyes dart toward the side aisle before returning to Tommaso.")
dialogue("GABRIELE", "And before you ask, I went on Palm Sunday and never saw him. Yesterday a boy brought two more florins to my door, asking me to stand right here during Easter Mass on Sunday.")
answer = show_choice(
    "How do you answer Gabriele?",
    [
        Choice(
            title="A glass-painter looks up at the windows, Gabriele. Not at the floor.",
            value="confront"
        ),
        Choice(
            title="Leave the two florins behind and do not come here on Sunday. Something about this is wrong.",
            value="plead"
        ),
        Choice(
            title=[("italic fg:#888888", "Say nothing. Memorise the distances Gabriele has paced out between the choir and the side doors.")],
            value="observe"
        )
    ]
)
if answer == "confront":
    dialogue("GABRIELE", "Do not start, Tommaso. I am a painter, not a magistrate. If a rich man pays eight florins for a floor plan, I draw the floor.")
    narration("His voice drops, sharper now.")
    if holds_drawing == True:
        dialogue("GABRIELE", "Besides, you have my old study in the workshop chest. Keep your head down and let me take my coin.")
    else:
        dialogue("GABRIELE", "You would not even hold onto my old study when I asked you to, so keep out of my affairs now and let me take my coin.")
    suspicion += 1
    confidence += 1
    gabriele_trust -= 1
elif answer == "plead":
    if gabriele_trust >= 3:
        narration("Gabriele hesitates, his hand tightening on the rolled parchment.")
        dialogue("GABRIELE", "You stood up for me when Andrea tore my work apart. I know you mean well.")
        memory_callback("Gabriele")
        console.print()
        dialogue("GABRIELE", "I cannot give back money I have already spent on rent and pigments. I will stay at the back of the nave on Sunday, nowhere near the choir. I swear it.")
    else:
        dialogue("GABRIELE", "You always think the worst of everyone. I am going to Mass on Sunday, and that is the end of it.")
    suspicion += 1
    caution += 1
elif answer == "observe":
    narration("Twelve paces from the side sacristy door to the altar rail. Six paces from the choir entrance. No guards. No barriers.")
    unlock_achievement("twelve_paces")
    dialogue("GABRIELE", "Well? Say something, then.")
    dialogue("TOMMASO", "Only that Andrea will wonder where we both are.")
    suspicion += 2
    caution += 1
time.sleep(0.7)
clear()
switch_music("Lucia.mp3", volume=0.5)
console.print("[bold]Scene III - Good Friday[/bold]")
narration("Good Friday, not a single church bell rings across Florence, and the shutters of the workshops remain closed.")
narration("Lucia damp from the street, setting her sewing basket down harder than usual.")
dialogue("TOMMASO", "You are soaked. Did the steward keep you until dark on Good Friday?")
dialogue("LUCIA", "Worse, the household has been in an uproar since midday.")
narration("She unties her wet shawl and sits beside the table.")

if lucia_listening == True:
    memory_callback("Lucia")
    dialogue("LUCIA", "You told me to listen, so I did. Today I had to carry those wide-cut cloaks up to the gallery myself because the steward was busy in the courtyard.")
    dialogue("TOMMASO", "And?")
    dialogue("LUCIA", "One of the guests was buckling a short steel dagger beneath his tunic, the kind meant for close quarters, not travel. And the Roman soldier was arguing in whispers with a priest.")
    narration("Lucia wraps her hands around her.")
    dialogue("LUCIA", "The soldier refused to draw blood inside a church during Mass. So two priests agreed to stand near the altar in his place on Sunday.")
    suspicion += 2

else:
    dialogue("LUCIA", "I tried to keep my head down as you said, yet even in the sewing room you could hear them shouting behind the study door.")
    dialogue("TOMMASO", "Who was shouting?")
    dialogue("LUCIA", "That Roman guest and one of the priests. The steward hurried me out before I could catch more, only muttering that everyone in the house must be ready to ride out of Florence the moment Easter Mass ends.")
    suspicion += 1

answer = show_choice(
    "Lucia is watching your face. What do you say?",
    [
        Choice(
            title="Gabriele drew the choir for those men, Lucia. And they paid him to stand there on Sunday.",
            value="admit"
        ),
        Choice(
            title="Say nothing of what you saw to anyone not even the other servants. Promise me.",
            value="protect"
        ),
        Choice(
            title="Tomorrow is Easter Eve. Someone has to be warned before Sunday morning.",
            value="determined"
        )
    ]
)

if answer == "admit":
    narration("Lucia stares at him.")
    dialogue("LUCIA", "Madonna Santa... Tommaso, that is no commission. That is a trap.")
    lucia_trust += 1
    lucia_knows_about_stranger = True
elif answer == "protect":
    dialogue("LUCIA", "Do you think me a fool, Tommaso? I have no wish to end up in the Bargello cells.")
    caution += 1
elif answer == "determined":
    dialogue("LUCIA", "Warned? Who would take the word of an apprentice and a seamstress against great houses?")
    dialogue("TOMMASO", "Someone has to listen.")
    confidence += 1
time.sleep(0.7)
clear()
switch_music("The Workshop.mp3")
console.print("[bold]Scene IV - Easter Eve[/bold]")
console.print("Florence 25 April 1478")
time.sleep(0.7)
narration("In the workshop, Andrea has covered Madonna Beatrice's unfinished panel with a clean linen cloth. Gabriele left before midday.")

beatrice_available = beatrice_door_open or beatrice_interest >= 3

if beatrice_available:
    beatrice_choice = Choice(
        title=[("italic fg:#888888", "Slip to the side door of Madonna Beatrice's house.")],
        value="warn_beatrice"
    )
else:
    beatrice_choice = Choice(
        title=[("italic fg:#888888", "Go to Madonna Beatrice's house (you have no leave to call at her door)")],
        value="warn_beatrice",
        disabled="She gave you no leave to call"
    )

answer = show_choice(
    "Before Easter morning arrives, whom do you try to warn?",
    [
        Choice(
            title=[("italic fg:#888888", "Find Gabriele and urge him not to go to the cathedral tomorrow.")],
            value="warn_gabriele"
        ),
        Choice(
            title=[("italic fg:#888888", "Ask Lucia to stay home from her employer's house tomorrow.")],
            value="warn_lucia"
        ),
        Choice(
            title=[("italic fg:#888888", "Return to the workshop and speak plainly to Master Andrea.")],
            value="warn_andrea"
        ),
        beatrice_choice
    ]
)

if answer == "warn_gabriele":
    warned_person = "gabriele"
    narration("Tommaso hurries through the alleys to Gabriele's lodgings near San Lorenzo, knocking on the door.")
    narration("After a long pause, his landlady opens it.")
    dialogue("LANDLADY", "He is not here. Went out at dusk with his new purse and told me not to wait up.")
    dialogue("TOMMASO", "Tell him not to set foot in the cathedral tomorrow. Not even at the back of the nave.")
    narration("She grunts and closes the latch.")

elif answer == "warn_lucia":
    warned_person = "lucia"
    dialogue("TOMMASO", "Stay here tomorrow, Lucia. Tell the steward you are feverish.")
    dialogue("LUCIA", "On Easter Sunday? With half the city's gentry visiting the house? If I do not appear, I shall lose my place by Monday.")
    if lucia_trust >= 3:
        dialogue("LUCIA", "I know why you are asking. I will stay in the lower kitchens and leave the moment the midday meal is served. I promise.")
        lucia_trust += 1
    else:
        dialogue("LUCIA", "I have survived in that house long enough without you telling me when to work.")

elif answer == "warn_andrea":
    warned_person = "andrea"
    dialogue("TOMMASO", "Master, something is wrong about Gabriele's commission. Tomorrow during High Mass—")
    if andrea_confided == True:
        dialogue("ANDREA", "We already spoke of this, Tommaso. Keep your head down tomorrow, say your prayers, and let great men settle their own affairs.")
        memory_note("Andrea")
        if promised_andrea == True:
            dialogue("ANDREA", "You gave me your word to say nothing. Keep it.")
    else:
        dialogue("ANDREA", "You are letting Holy Week shadows frighten you, boy. Go home and rest before morning.")

elif answer == "warn_beatrice":
    switch_music("Beatrice.mp3")
    warned_person = "beatrice"
    narration("Tommaso slips along the quiet lane beside Beatrice's palazzo.")
    narration("Beatrice stands beneath the colonnade, wrapped in a dark woollen cloak.")
    dialogue("TOMMASO", "Madonna, forgive the hour. The man who paid Gabriele, he paid him again to stand beside the choir tomorrow during High Mass.")
    if told_beatrice == True:
        dialogue("BEATRICE", "So the canons' gossip had teeth after all. It is well you spoke plainly to me when you did.")
        memory_callback("Beatrice")
    else:
        dialogue("BEATRICE", "You choose a late hour to bring me half-stories, Tommaso.")
    dialogue("BEATRICE", "It is too late tonight to stop wheels that are already turning. Say nothing to anyone else.")
    dialogue("BEATRICE", "Tomorrow in the cathedral, keep near the outer pillars and do not linger once the Host is raised.")
    beatrice_interest += 1

console.print("[bold]End of Chapter IV[/bold]")
time.sleep(0.7)
clear()
time.sleep(0.3)
switch_music("The Workshop.mp3")
console.print("[bold]Chapter V - The Painted Traitors[/bold]")
console.print("Florence 26 April 1478")
console.print("[bold]Scene I - Santa Maria del Fiore[/bold]")
time.sleep(0.7)

narration("Easter morning. Every bell in Florence rings at once.")
narration("Inside, the cathedral is packed from the west doors to the marble enclosure of the choir. Andrea stands beside Tommaso near one of the massive stone piers.")
dialogue("ANDREA", "Keep your eyes on the altar, and your tongue still.")

narration("Near the choir rail, Tommaso spots Gabriele.")
narration("Below the choir, Lorenzo and Giuliano de' Medici stand unguarded near the high altar, surrounded by Florentine nobles and the young Cardinal Riario.")

if suspicion >= 4:
    narration("Tommaso's eyes move along the edge of the crowd.")
    if noticed_ring == True:
        narration("Two paces behind Giuliano stands a stranger, Tommaso recognises the ring on his right hand. It is the man from the loggia.")
        narration("Beside him stand two priests.")
    elif man_noticed_you == True:
        narration("Two paces behind Giuliano de' Medici, stands a stranger. His eyes lock onto Tommaso's before turning back toward the altar. It is the man from the loggia.")
    else:
        narration("Two paces behind Giuliano de' Medici, stands a stranger.")
elif suspicion >= 2:
    narration("Tommaso notices that several people near the altar are watching the congregation rather than the service.")
else:
    narration("Incense rises beneath the dome.")

narration("At the high altar, the priest lifts the Host. The cathedral bell rings out one, twice.")
time.sleep(1.5)
dialogue("VOICE", "Take that, traitor!")
switch_music("Murder.mp3", volume=0.3)
narration("Giuliano de' Medici staggers backward beside the choir rail as blades strike him.")
dialogue("ANDREA", "Tommaso! Stay close to the pillar!")

if gabriele_trust >= 3:
    gabriele_choice = Choice(
        title=[("italic fg:#888888", "Push through the crowd toward the choir to pull Gabriele out before the guards seize him.")],
        value="save_gabriele"
    )
else:
    gabriele_choice = Choice(
        title=[("italic fg:#888888", "Push through the crowd toward the choir for Gabriele.")],
        value="save_gabriele",
        disabled="Gabriele no longer trusts you enough to follow"
    )

if lucia_trust >= 3:
    lucia_choice = Choice(
        title=[("italic fg:#888888", "Slip out the side door and run to Lucia's household before the mob reaches it.")],
        value="save_lucia"
    )
else:
    lucia_choice = Choice(
        title=[("italic fg:#888888", "Run to Lucia's household to bring her out.")],
        value="save_lucia",
        disabled="Lucia will not let you decide for her"
    )
if told_beatrice == True and holds_drawing == True:
    beatrice_choice = Choice(
        title=[("italic fg:#888888", "Run from the crowd and take Gabriele's drawing to Madonna Beatrice.")],
        value="go_beatrice"
    )
else:
    beatrice_choice = Choice(
        title=[("italic fg:#888888", "Go to Madonna Beatrice's house.")],
        value="go_beatrice",
        disabled="You have nothing to bring Madonna Beatrice"
    )

final_choice = show_choice(
    "The cathedral is tearing itself apart. What do you do?",
    [
        Choice(
            title=[("italic fg:#888888", "Stay beside Master Andrea and make your way back to the workshop.")],
            value="stay_andrea"
        ),
        gabriele_choice,
        lucia_choice,
        beatrice_choice
    ]
)
time.sleep(0.7)
clear()
console.print("[bold]Scene II - Santa Maria del Fiore[/bold]")
time.sleep(0.7)
narration("Shouts echo beneath the dome as the congregation surges toward the doors.")
narration("Near the high altar, armed men close around Lorenzo de' Medici, forcing him back toward the bronze doors of the sacristy. Giuliano lies motionless on the marble.")
if final_choice == "stay_andrea":
    caution += 1
    narration("Andrea catches Tommaso by the sleeve and pulls him back.")
    dialogue("ANDREA", "Move. Keep your head down and do not look back.")
    if warned_person == "beatrice":
        narration("Remembering Beatrice's warning, Tommaso stays close to the outer aisle, slipping through a narrow side door before the city guards bar the main entrance.")
    else:
        narration("They force their way along the outer aisle, slipping through a narrow side door just as armed guards begin barring the main entrance.")

    narration("The streets beyond the piazza are already filling with men carrying weapons.")
    narration("Andrea and Tommaso do not stop until they reach the workshop.")
    console.print("Inside the workshop")
    switch_music("The Workshop.mp3")
    if andrea_confided == True:
        andrea_trust += 1
        dialogue("ANDREA", "He was standing beside the choir when the blades came out.")
        memory_callback("Andrea")
        dialogue("TOMMASO", "You saw him?")
        dialogue("ANDREA", "I saw enough. When the magistrates begin asking who mapped that church for the Pazzi, they will not stop at the boy who held the chalk.")
    else:
        dialogue("ANDREA", "We were here all morning, repairing panels. Remember that if anyone knocks.")
    if holds_drawing == True:
        narration("Tommaso looks toward the wooden chest where he put Gabriele's sketch.")
        narration("He lifts the parchment from the chest and drops it onto the coals.")
        narration("Andrea watches as the paper curls and burns.")
        holds_drawing = False
        caution += 1

    if promised_andrea == True:
        dialogue("ANDREA", "You remember what you promised me, Tommaso.")
        memory_callback("Andrea")
        dialogue("TOMMASO", "I remember, Master. Not a word.")
    narration("Boots pass quickly outside the shuttered door. In the street, a guard calls out that a young painter has been taken near the choir rail.")
    narration("Andrea does not look toward the window. He picks up his scraper and returns to the wooden panel.")
    dialogue("ANDREA", "The panel will not prepare itself, Tommaso. Get back to work.")
    ending = "safe_hands"

elif final_choice == "go_beatrice":
    ambition += 1
    confidence += 1
    beatrice_interest += 1
    andrea_trust -= 1
    if warned_person == "beatrice":
        narration("Remembering Beatrice's warning, Tommaso stays close to the outer aisle, slipping through a narrow side door before the city guards bar the main entrance.")
    else:
        narration("Tommaso forces his way along the outer aisle, slipping through a side door.")
    narration("He goes to the empty workshop and takes the parchment from the wooden chest.")
    narration("Keeping away from the piazza, he reaches the side door of Madonna Beatrice's house.")
    time.sleep(0.7)
    clear()
    switch_music("Beatrice.mp3")
    console.print("[bold]Scene III - Madonna Beatrice's House[/bold]")
    time.sleep(0.7)
    narration("The steward leads him into the study.")
    dialogue("BEATRICE", "You have brought something.")
    memory_callback("Beatrice")
    narration("Tommaso lays Gabriele's study of the cathedral on her desk.")
    if noticed_ring == True:
        dialogue("TOMMASO", "The man who paid Gabriele wore a signet ring turned inward, Madonna. This is the cathedral he paid to have drawn.")
    else:
        dialogue("TOMMASO", "This is Gabriele's earlier study of the cathedral, Madonna. You can see where the figures were marked.")
    narration("Beatrice unrolls the parchment and examines it in silence.")
    dialogue("BEATRICE", "Lorenzo is alive, though Giuliano is dead. Before nightfall, the Signoria will want to know who stood with the Medici and who did not.")
    narration("She rolls the parchment.")
    dialogue("BEATRICE", "This will answer for my house. When the city is quiet again, come back to me. I will have work for you.")
    holds_drawing = False
    ending = "patrons_man"

elif final_choice == "save_gabriele":
    narration("Tommaso pushes against the surging crowd toward the marble rail of the choir.")
    narration("He catches Gabriele's sleeve and drags him through the priests' passage behind the choir just as Medici retainers rush up the steps with drawn swords.")
    narration("Gabriele leans against the stone wall, catching his breath.")
    dialogue("GABRIELE", "Giuliano, right where I marked the—")
    dialogue("TOMMASO", "Did you know what they meant to do?")
    dialogue("GABRIELE", "Know? I drew a church. I needed the money.")
    dialogue("TOMMASO", "We cannot stay in the street. Come on.")
    console.print("Inside the workshop")
    switch_music("The Workshop.mp3")
    if warned_person == "gabriele":
        dialogue("TOMMASO", "I went to your lodgings last night to warn you away from the cathedral.")
        dialogue("GABRIELE", "My landlady said nothing. I came back at dawn and went straight to Mass.")
    dialogue("GABRIELE", "If the guards search the city, they will ask who measured the choir.")
    burned_evidence = False
    if holds_drawing == True:
        narration("Tommaso crosses to the wooden chest and lifts out Gabriele's earlier study of the cathedral.")
        memory_callback("Gabriele")
        answer = show_choice(
            "The fire pit still has coals. What do you do?",
            [
                Choice(
                    title=[("italic fg:#888888", "Burn the drawing to get rid of the incriminating evidence")],
                    value="burn"
                ),
                Choice(
                    title=[("italic fg:#888888", "Keep the drawing (it might serve as proof of innocence)")],
                    value="keep"
                )
            ]
        )
        if answer == "burn":
            narration("Tommaso throws the sketch into the fire pit, the paper's edges curling as it burns.")
            holds_drawing = False
            burned_evidence = True
            caution += 1
        elif answer == "keep":
            narration("Tommaso places the drawing back in the chest.")
            dialogue("GABRIELE", "What are you doing?")
            dialogue("TOMMASO", "It could be proof of who paid you.")
            ambition += 1
            suspicion += 1
    else:
        narration("Gabriele reaches inside his doublet, pulling out the folded drawing he carried, and stares at it.")
        dialogue("GABRIELE", "The choir study, if the guards search my lodgings they will find it before nightfall.")
        narration("He drops the drawing in his hand onto the coals in the fire pit.")
        dialogue("GABRIELE", "It makes no difference. My hand is on the other sheet, and my landlady knows where I work.")

    narration("Outside, the bells of the Palazzo Vecchio begin to ring.")
    if burned_evidence == True:
        dialogue("TOMMASO", "Nothing with your hand on it remains here or at your lodgings.")
        narration("Tommaso lifts his spare woollen cloak.")
        dialogue("TOMMASO", "Put this on and keep the hood forward. The small gates along the river will not be barred until the Signoria posts names.")
        dialogue("GABRIELE", "Come with me, Tommaso. If they question Andrea—")
        dialogue("TOMMASO", "Andrea will say I was here all morning. I can't leave Lucia alone in Florence.")
        narration("Gabriele pulls the hood over his head.")
        dialogue("GABRIELE", "I will send word once I am past the hills.")
        dialogue("TOMMASO", "Good luck, fratello mio!")
    else:
        dialogue("GABRIELE", "If I go near the gates now, the watch will take me before I reach the wall.")
        dialogue("TOMMASO", "Stay here until dark.")
        dialogue("GABRIELE", "And if the guards come to Andrea's door?")
        dialogue("TOMMASO", "Then they find us both, fratello mio.")
    ending = "loyal_friend"

elif final_choice == "save_lucia":
    switch_music("Lucia.mp3", volume=0.5)
    narration("Tommaso turns from the pillar and forces his way out through the western doors before the crowd can block the steps.")
    narration("He runs toward the Pazzi household where Lucia works.")
    if warned_person == "lucia":
        narration("At the corner of the street, the courtyard gate stands half open. Lucia is waiting beneath the archway.")
        dialogue("LUCIA", "I heard the bells. Are you hurt?")
        dialogue("TOMMASO", "No. Come away from the house before the mob reaches it.")
    else:
        narration("Inside the courtyard, servants are hurrying toward the back lanes.")
        dialogue("TOMMASO", "Lucia! Come with me.")
        dialogue("LUCIA", "What happened?")
        dialogue("TOMMASO", "Giuliano de' Medici is dead. Anyone serving this house will be taken before noon.")
    console.print("At Their Rooms Near Santa Croce")
    narration("Tommaso bolts the wooden door.")
    dialogue("LUCIA", "The household was already half empty when you arrived. The steward ordered the horses saddled before the bells even stopped.")
    if warned_person == "lucia":
        dialogue("LUCIA", "I kept near the kitchen door all morning.")
    if lucia_listening == True:
        memory_callback("Lucia")
        dialogue("LUCIA", "You asked me to listen in that house. I stayed longer than I meant to because of what you asked.")
        dialogue("TOMMASO", "I did not know they would strike today.")
        dialogue("LUCIA", "No. You only wanted me to be your ears.")
    if lucia_knows_about_stranger == True:
        dialogue("LUCIA", "And Gabriele? He was in the cathedral.")
        dialogue("TOMMASO", "I left him near the choir. There was no time.")
        narration("Lucia looks down at the table, saying nothing for a moment.")
    dialogue("TOMMASO", "Stay inside until the streets are quiet. The watch will question anyone who served the Pazzi.")
    dialogue("LUCIA", "I have lost my place, not my sense.")
    narration("She walks to the table.")
    dialogue("LUCIA", "I will stay off the main streets today. Tomorrow, when the gates open again, I will find another household myself.")
    dialogue("TOMMASO", "Lucia—")
    dialogue("LUCIA", "You cannot lock me in a room. Go back to Andrea's workshop before someone notices you are missing.")
    ending = "her_own_master"

console.print("[bold]End of Chapter V[/bold]")
time.sleep(0.7)

record_ending(ending)

if ending == "safe_hands":
    show_ending(
        "Safe Hands",
        "Ending I of IV",
        "You stayed beside Master Andrea, kept your silence, and returned to the workshop bench while Florence answered for the conspiracy."
    )
elif ending == "patrons_man":
    show_ending(
        "The Patron's Man",
        "Ending II of IV",
        "You brought Gabriele's study of the choir to Madonna Beatrice, trading the proof in your keeping for the favour of a powerful house."
    )
elif ending == "loyal_friend":
    show_ending(
        "The Loyal Friend",
        "Ending III of IV",
        "You pulled Gabriele from the cathedral before the guards could take him, choosing loyalty to your friend over your own safety."
    )
elif ending == "her_own_master":
    show_ending(
        "Her Own Master",
        "Ending IV of IV",
        "You left the cathedral to bring Lucia away from the Pazzi household, only to find she would decide her own future once the streets cleared."
    )

console.print("\n[bold]Epilogue - May 1478[/bold]")
console.print("Florence, Two Weeks After Easter")
if ending == "patrons_man":
    switch_music("Beatrice.mp3")
    console.print("[bold]Scene I - Madonna Beatrice's House[/bold]")
else:
    switch_music("The Workshop.mp3")
    console.print("[bold]Scene I - The Workshop[/bold]")
time.sleep(0.7)

narration("By May, the bells of Florence ring only for the hours.")
narration("Lorenzo de' Medici governs the city alone.")

if ending == "loyal_friend":
    if burned_evidence == True:
        narration("A letter lies beside the pigment jars.")
        narration("Gabriele has found work with a fresco painter near San Petronio.")
    else:
        narration("Gabriele slipped past the river, leaving everything behind.")
        narration("The magistrates found his original sketch. His name remains posted at the Bargello.")
elif ending == "patrons_man":
    narration("The watch arrested Gabriele on Easter Sunday.")
    narration("The magistrates used his original study of the cathedral as evidence. Within the week, he was executed.")
else:
    narration("The city guards seized Gabriele beside the choir rail before the cathedral doors were locked.")
    if holds_drawing == True:
        narration("Though Tommaso kept the earlier study, the finished drawing in Gabriele's doublet was enough for the Bargello.")
    else:
        narration("The guards found his first study of the choir at his lodgings before dark.")
    narration("Questioned for three days and unable to name the man who paid him, he was banished from Florentine ground.")


if ending == "her_own_master":
    switch_music("Lucia.mp3", volume=0.5)
    narration("Lucia had found a new place sewing linens for a wool merchant's household near Orsanmichele.")
elif lucia_trust >= 3 or warned_person == "lucia":
    switch_music("Lucia.mp3", volume=0.5)
    narration("Because she kept to the kitchens, Lucia slipped out of the Pazzi house before the crowd broke the courtyard gate.")
    narration("She has taken sewing work near Santa Croce.")
elif lucia_listening == True:
    switch_music("Theme.mp3")
    narration("The Signoria's officers questioned every servant who had remained in the Pazzi house on Easter morning, Lucia among them.")
    narration("She was released after two days. She moved out of her room.")
else:
    switch_music("Theme.mp3")
    narration("Lucia left the Pazzi household after Mass.")
    narration("Without a reference from her former master, she struggles to find work.")


if ending == "patrons_man":
    switch_music("Beatrice.mp3")
    narration("Madonna Beatrice's steward enters the room before noon.")
    dialogue("STEWARD", "Madonna Beatrice is satisfied with the panel. She wishes you to measure the side wall of her chapel tomorrow.")
    dialogue("TOMMASO", "I will begin in the morning.")
else:
    switch_music("The Workshop.mp3")
    if told_beatrice == True:
        narration("Madonna Beatrice's steward settled the pay for the panel, leaving word that she will call upon the workshop again in the autumn.")
    else:
        narration("Madonna Beatrice withdrew to her villa at Fiesole until the trials ended, leaving her steward to pay the sum owed for the panel.")
    if andrea_confided == True and promised_andrea == True:
        dialogue("ANDREA", "The magistrates have finished questioning the guild workshops.")
        dialogue("TOMMASO", "And the panel, Master?")
        dialogue("ANDREA", "Finish before dusk. There is always work for a steady hand.")
    elif andrea_trust >= 3:
        dialogue("ANDREA", "Your father would have been pleased with the brushwork on the border.")
        dialogue("TOMMASO", "Thank you, Master.")
        dialogue("ANDREA", "Take your time with the glaze. There is no need to hurry now.")
    else:
        dialogue("ANDREA", "Do not let the blue pool along the hem. Take care with the panel.")
        dialogue("TOMMASO", "Yes, Master.")

if drawing_style == "weary":
    narration("Tommaso traces a fine brush, softening the shadow beneath the Madonna's eyes.")
elif drawing_style == "challenging":
    narration("Tommaso traces a fine brush, sharpening the line of the Madonna's gaze.")
else:
    narration("Tommaso traces a fine brush, smoothing the fold of the Madonna's mantle.")

if ambition >= caution and ambition >= confidence:
    narration("He sets aside the initial sketch and finishes the border to his own design.")
elif confidence >= caution:
    narration("He paints without hesitation, his hand steady on the wood.")
else:
    narration("He keeps his brush within the traced lines, working slowly until the surface is even.")

switch_music("Theme.mp3")
time.sleep(1.5)
clear()

unlocked_count = sum(1 for item in achievements.values() if item["unlocked"])
unlocked_endings_count = sum(1 for item in endings.values() if item["unlocked"])
end_card = (
    "\n          𝕿𝖍𝖊 𝕻𝖆𝖎𝖓𝖙𝖊𝖉 𝕿𝖗𝖆𝖎𝖙𝖔𝖗𝖘          \n"
    "──────────────────────────────────────\n"
    f"     [bold #D6AD60]Achievements Unlocked: {unlocked_count} / {len(achievements)}[/bold #D6AD60]\n"
    f"     [bold #8796B8]Endings Unlocked: {unlocked_endings_count} / {len(endings)}[/bold #8796B8]\n\n"
    "        [dim][ Press ENTER to Exit ][/dim]\n"
)
console.print(Align.center(end_card))
input()
pygame.mixer.music.fadeout(2000)
time.sleep(2.0)