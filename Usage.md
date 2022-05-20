
This entire section is dedicated to testing exactly what you want, through card options and editing.

# Definitions used
**Binary Field:**
A field that checks whether it is filled or not with any value, say `1`.
The default is implied by the name of the field, and a value of "true" means that the field is filled.
For example, the `IsSentenceCard` field will turn the card into a sentence card if filled.
If it is not filled, then the card will be a word card.
To fill a field automatically, see here (TODO).

**Note vs Card** (Anki fundamentals):
In a nutshell, a note is a collection of fillable fields.
One note can create multiple cards, and cards are the actual things you see and study off of.
See the official Anki documentation
[here](https://docs.ankiweb.net/getting-started.html#key-concepts)
for additional information.

**PA:** Short for "Pitch Accent".


# What on earth am I looking at!? (Feature Summary)
(WIP)

A lot is displayed by default just on the front side alone,
so understanding how these are used is essential to properly using the main card type.


| [[assets/nisemono_front.png]] |
|:--:|
| Example vocab card (front) |

Breaking down the components of the above card:
* The green circle indicates if and how I should test the pitch accent.
  This is explained in [a later section](usage#testing-pitch-accent).
* The audio button plays the entire sentence audio.
* There is a collapsible field to show the entire sentence, with its furigana readings.
* The top right contains what is being tested (sentence or vocab card, and what level pitch accent is tested).

How I mark the card as correct is the following:
**NEITHER** the audio button and show entire sentence field should
be used to assist in your answer. The reason why I have these in the front is because
if I have an answer that I'm not confident in, or if this is the first time I see the card,
I use these fields to test my hearing before I flip the card and see the true answer on the back side.

If that is not useful for you, you are free to ignore or remove those sections entirely
in your note type.


(TODO) show difference in sentence card with the show/hide button

Above is an example of a sentence card, that tests word level pitch accent.
Apart from the displayed content, the main difference between a sentence and vocab card
is the `Show` button.
This button is only showed for this specific type of card
(sentence card + word level pitch accent),
and this button is used to reveal the unknown word.

(TODO) when "show" is clicked

How I mark the card as correct is the following:
After guessing the meaning of the card, if I don't know what the unknown word is,
I reveal what the hidden word is using the `Show` button.
Afterwards, I guess the pitch accent of the word.


| [[assets/nisemono_back.png]] |
|:--:|
| Example vocab card (back) |


The backside is mostly self explanatory. We note the following potentially non-obvious features:
* Images are zoomable by clicking on them, including Yomichan-imported images.
* Furigana is shown by hovering over the sentence (right above the definitions.)
* The tested word is automatically highlighted.
* All bolded entries in the definition are also highlighted, to make the bolded content stand out more.
* Many collapsible sections exist to reduce vertical space usage.
* The image size is automatically adjusted based off of the length of the definition
  and the aspect ratio of the image.
  Ideally, images should a 1:1 aspect ratio or wider, and 16:9 works the best.



# Card types
(WIP)

* figure out how to combine this section with the above to make the explanations more seamless
* might just explain the card types + features surrounding it

## Vocab
Only the tested word is shown at the front.
No changes have to be made to the fields to use a vocab card.
* tests reading and meaning for the word

## Sentence
The entire sentence is shown at the front.
* tests reading and meaning for entire sentence, as well as base form of the verb if applicable

(TODO) separate picture and make them all use the same card
| [[assets/vocab_vs_sentence_card.png]] |
|:--:|
| An example with a vocab card at the top and a sentence card at the bottom. |


## (EXPERIMENTAL) Hybrid
I recently added a field called `IsHybridCard`,
to experiment with a card type that is similar to a combination of the generic vocab sentence card.
Until I am happy with the possible formats,
**THIS FORMAT IS SUBJECT TO CHANGE, USE WITH CAUTION.**

**Hybrid (Vocab) Card**
* Formally called the "Fallback Card" as defined [here](https://tatsumoto.neocities.org/blog/discussing-various-card-templates.html#fallback-cards)
* This is a word card, but allows seeing the sentence if you require additional context, by hovering over the word.
* The main difference between this and a vocab card is that you do NOT fail the card if you require the sentence to understand the word.
* how to tell the difference between a hybrid card and a vocab card: a yellow underline is present under the word for a hybrid card

**Hybrid (Sentence) Card**
* functionally the same as the above, but you test different things
* how to test:
  * guess the reading without hovering over the word
  * after guessing the reading, hover over the word and test as if it was a sentence card
  * TODO: make this a click to show instead of a hover to show (and make sure the clicking is togglable)
* how to tell the difference between hybrid word and hybrid sentence: the underline will be white instead of yellow


## discussion of the various card types so far
* will likely remove this section at some point, or if not, have to clean up

|  Card Type  | Retention | Review time | Difficulty |
|-------------|-----------|-------------|------------|
| Vocab       | Low       | Fast        | High       |
| Sentence    | High      | Slow        | Medium     |
| Hybrid (V)  | High      | Medium-Fast | Low        |
| Hybrid (S)  | Medium    | Slow        | Medium     |

* motivation behind word cards:
  * very fast review times
  * great for concrete nouns and words that do not require context to be understood
    (i.e. words like pillar, bell, Hokkaido, etc.)
  * drawback: more difficult than most other card types, therefore retention is lowered
* motivation behind sentence cards:
  * better mimics what you'll be seeing, i.e. words with context
  * great for when you want to test:
    * grammar points (generally requires context to understand the meaning)
    * other details in a sentence
  * drawback: tests many things, slow review times, may memorize words based purely off of context
* motivation behind hybrid (sentence) cards:
  * very similar to sentence cards
  * recognize the word without context to avoid context-dependent memories
  * for me, great when:
     * you want to test a sentence,
     * tested word is at the far end of the sentence, and
     * it contains kanji that I don't recognize / not familiar with
  * drawback: slightly increases review time and difficulty compared to sentence cards
* motivation behind hybrid (word) cards (compared to word cards):
  * explained in the fallback card post
  * great overall card type for when the tested word does not fall into any of the above categories
  * tl;dr faster reviews with the benefits of sentence cards (context)
  * drawback: slightly increases review time compared to word cards



# Modifying the Front Side
The default card type is a vocab card.
* To change the card to a sentence card, toggle the `IsSentenceCard` field.
* To change the card to a hybrid (vocab) card, toggle the `IsHybridCard` field.
* To change the card to a hybrid (sentence) card, toggle the `IsHybridCard` and `HybridIsSentenceCard` field.


## Full control over the display
Vocab cards show the `Word` field and sentence cards show the `Sentence` fields by default.
However, you can modify what is exactly shown in the front by using the `AltDisplay` field.
For example, I personally use the `Sentence` field to contain text for the entire audio clip.
If I want to test only a portion of the sentence, I put what I want to test into the `AltDisplay` field.


| [[assets/altdisplay.png]] |
|:--:|
| Notice how the section at the bottom (`Sentence`) is different from the tested sentence at the top. |



One nice feature is that the `AltDisplay` has hoverable furigana text enabled by default.
In other words, you can use furigana in the field.
I personally use this to insert furigana for certain names, since I'm usually not
testing myself on how to read a name.


| [[assets/furigana_altdisplay.png]] |
|:--:|
| A picture of the front display, with the cursor over the text. |


Similarly, if you are using a vocab card, you can use `AltDisplay`
to show something that differs from the `Word` field.


## Hints
Finally, you can include a customized hint to show at the front of the card, by using the `Hint` field.
This will show as a collapsible field at the front of card.


| [[assets/hint.png]] |
|:--:|
| Showcasing how hints are shown and hidden. Hints are hidden by default. |


If you do not want the hint to be hidden by default, you can use the `HintNotHidden` field instead.


# Modifying the Back Side
Not much has to be said about modifying the back side of the card.

The `PrimaryDefinition` field contains the main content, and should be the main field to edit
if one wants to put down more notes about the card.
I personally use this to write down important grammar points, pitch accent info, etc.
on top of the defintions.

The `AdditionalNotes` field is useful if you want to put down even more notes,
but keep it in a collapsible field to reduce vertical space.
I personally use it to write down the context of the scene,
and other notes that aren't completely crutial to understanding the tested content.



# Testing Pitch Accent
This note type provides many options to target exactly what parts of pitch accent
you want to test yourself on. Let's start out with the basics...


## "Wait, I don't want to test pitch accent!!"
If you do not want to test pitch accent,
all you have to do is fill the `PADoNotShowInfoLegacy` by default.
This will remove the PA indicator at the front of the card,
and you can now safely ignore this entire section.


<!--
## "I want to make a transition to test pitch accent at some point..."
**(WIP)**
This section is a WIP,
because I'm not 100% sure what the best way to test pitch accent is as of writing this.
It might change in the future.

My current recommendation is to batch create separate word PA and sentence PA cards
from your existing cards, and review those in a separate deck
Afterwards, every new card should test at least word pitch accent,
and have a separate sentence PA card....
This is 100% doable with this note type, as long as you have a way to batch edit cards
(I personally use python scripting for that.)

To understand how to test pitch accent with these cards, see the section below:
-->


## "Of course I want to test pitch accent!"
Great! There are two main levels of pitch accent that can be tested with this note,
and that is word level and sentence level pitch accent.
How this card indicates what pitch accent is tested is by the PA indicator, which is a colored circle
to the left of the sentence or word.


| [[assets/pa_indicator_circles.png]] |
|:--:|
| The possible circles to the left of the display. |


Here are what the colors represent:

* **Green:** the entire display is tested.
  For example, if a sentence is displayed and the PA indicator is green,
  then sentence level pitch accent is tested.
  If a word is displayed, then the word pitch accent is tested.
* **Blue:** Only the word is tested within the sentence.
  To see the word that is tested, there is a button to toggle whether the word is highlighted or not.
  The word that is highlighted is exactly what is bolded in the `Sentence`
  (or `AltDisplay` / `AltDisplayPASentenceCard`) field.
* **Red:** Pitch accent should not be tested in any way.

If you ever forget what the colors mean, you can hover your mouse over the circle to
get a description of what is being tested.
Alternatively, you can look at the top right of the screen and look at the value after the `/`.


| [[assets/pa_indicator_hover.png]] |
|:--:|
| The PA indicator when the cursor hovers over it. |


Finally, here is how to select what pitch accent being tested:
* By default, the entire display is tested.
* To test just the word pitch accent, fill the `PATestOnlyWord` field.
* To create completely separate cards to just test pitch accent on,
  use the fields `PASeparateSentenceCard` and/or `PASeparateWordCard`.
* **NOTE:** if a PA word card is created, then the default card does not test pitch accent.
  Similarly, if a PA sentence card is created, then the default card only tests the word pitch accent.


#### What Pitch Accent is tested (summary)
The following shows the logic of how pitch accent is tested:
(TODO flowchart instead of if statements)
```
if (PADoNotShowInfoLegacy):
    - Pitch accent indicator is COMPLETELY REMOVED.
else if (PADoNotTest || PASeparateWordCard):
    - Pitch accent Indicator: Do not test pitch accent
else if (PATestOnlyWord || PASeparateSentenceCard):
    - Pitch accent Indicator: Test word level pitch accent
else:
    - Pitch accent Indicator: Test sentence level pitch accent (default value)
```


#### Modifying Pitch Accent
Editing the content in `WordPitch` requires some special attention.
To preserve the style and get expected results, you must use `Ctrl + Shift + x` when editing the field,
and edit the html tags directly. Use other cards as examples of what the html should look like.

The `WordPitch` field may have more than one pitch accent for a given word.
To choose which pitch accent is correct to the sentence,
one can bold the unused pitch accents to grey them out.


#### Modifying Pitch Accent Sentence Cards
The field `AltDisplayPASentenceCard` exists to customize the display of the
PA sentence card, if it exists.
It works similarly to `AltDisplay`, and takes priority over `AltDisplay`
in the PA sentence card.



| [[assets/bold_pa.png]] |
|:--:|
| The section on the left is bolded to grey it out. |



# Cloze Deletion Cards
Cloze deletion cards are simply a fancy way of saying "fill-in-the-blank cards".
To test yourself, you simply check if you can hear the correct word in the missing sections.

To create a cloze deletion card, simply fill in the `SeparateClozeDeletionCard` field.
The words that are hidden are exactly the words that are bolded in the `Sentence` field.


| [[assets/cloze_deletion_front.png]] |
|:--:|
| The highlighted words are automatically hidden. Note that this cards has two hidden words. |


| [[assets/cloze_deletion_back.png]] |
|:--:|
| The back side of the card. Note that I edited the reading field to include two words. |



# Miscellaneous Notes
* The contents of `Comment` does not appear in any card.
  You can use this to write down anything that you don't want to be shown in any card.
* The `Positions` field is populated with the pitch accent positions
  (indicates the mora of which the downstep happens).
  Although filled, this is currently UNUSED, and can be safely removed without any adverse effects.
* You might have noticed that there are multiple fields to display pitch accent.
  The main field that is used is the `WordPitch` field,
  because it is the easiest to edit.
  The reason for the other fields (`Graph` and `Position`) is to confirm that the
  pitch accent generated in `WordPitch` is "correct", in case of any doubts.


# Anki Field Reference
The following table provides a quick reference of what each field does.
If you are new to this card format, I recommend reading the above sections first
to better understand how the cards can be edited in the first place.

Notice: **bolded** fields are fields that are automatically filled,
and fields marked with a `*` are binary fields that can be customized by the user.

|  Anki Fields               | Yomichan Format |
|----------------------------|-----------------|
| **Word**                   | The tested word |
| **WordReading**            | Tested word with hiragana readings |
| **WordPitch**              | Word pitch info generated by the "AJT Pitch" Accent plugin |
| **PrimaryDefinition**      | The first group of definitions, shown automatically at the back of the card. I usually add to this field to place any information necessary to understand the card. |
| **Sentence**               | The full sentence. The tested word is indicated automatically by being bolded. To test more than one word, bold said words. |
| **SentenceReading**        | The above sentence with furigana automatically generated from the "AJT Furigana" plugin. |
|  AltDisplay                | An alternate display for either the word or sentence card. Use this to override what is shown in the front of the card. |
|  AltDisplayPASentenceCard  | Equivalent to the above, specifically for the Sentence Pitch Accent card (if it exists). |
|  AdditionalNotes           | A collapsible field to place text that you don't want to show up automatically in the back side of the card. This is to save vertical scrolling space used by the PrimaryDefinition field. I use this to field to write down the context of the scene, miscellaneous grammar notes, etc. |
|  Hint                      | A collapsible field shown at the front of the card. |
|  HintNotHidden             | A field shown at the front of the card. This is the equivalent of the `Hint` field above, but it is not enclosed in a collapsable section. In other words, its content is immediately shown. |
| *IsSentenceCard            | Whether the card tests the entire sentence or word. <br> *Default:* Tests only the word (i.e. the default card is a vocab card). |
| *IsHybridCard              | (EXPERIMENTAL, SUBJECT TO CHANGE) A hybrid word/sentence card type. Explained under card types (TODO link) <br> *Default:* Tests only the word (i.e. the default card is a vocab card). <br> *Note:* A card can only be one of: Hybrid, Sentence, Vocab. If a card is marked as a Sentence and Hybrid card in the fields, it will be a Hybrid card only.|
| *HybridIsSentenceCard      | Changes the hybrid card into a sentence hybrid card. Explained under card types (TODO link). |
| *PASeparateWordCard        | Whether we create another card to test just the pitch accent of the word. Also sets the PA Indicator of the main card to not test anything. <br> *Default:* No. |
| *PASeparateSentenceCard    | Whether we create another card to test the pitch accent of the entire sentence. Also sets the PA Indicator of the main card to test only the word. <br> *Default:* No. |
| *PATestOnlyWord            | Whether we test the pitch accent of only the word. <br> *Default:* No. (We test the pitch accent of the entire sentence or word ⸺   as according to `IsSentenceCard`)|
| *PADoNotTest               | Sets the PA indicator to not test anything. <br> *Default:* False. (We do indeed test the pitch accent) |
| *PADoNotShowInfoLegacy     | Completely removes the PA indicator. In other words, pitch accent is completely ignored, and implicitly goes untested. <br> *Default:* False (the PA indicator is always present). |
| *SeparateClozeDeletionCard | Whether we create another card to test just the hearing of the word. <br> *Default:* No. |
| **Picture**                | Extracted / custom photo of the scene |
| **WordAudio**              | Yomichan generated word audio |
| **SentenceAudio**          | Extracted sentence audio. Can be blank |
| **Graph**                  | Pitch accent graphs |
| **Position**               | Pitch accent positions (which mora contains the downstep). <br> NOTE: This field is currently unused. |
| **PASilence**              | Should be exactly `[sound:silence.wav]`. This field is present specifically to utilize an Anki hack to not automatically play audio, overriding the deck preferences if it says that audio is automatically played. **DO NOT CHANGE THIS!** Note that this hack does NOT work on Ankidroid, and this hack makes the replay audio button not function as expected. |
| **FrequenciesStylized**    | Exports all frequencies in a stylized list to show on the back side of all Anki cards. |
| **SecondaryDefinition**    | Secondary group of definitions, in a collapsible field, if it exists. Useful for monolingual transitions. |
| **ExtraDefinitions**       | Any other extra definitions, in a collapsible field, if it exists. |
|  Comment                   | Text that is not shown in any card. This is a place where you can write down notes without affecting the card itself. |




