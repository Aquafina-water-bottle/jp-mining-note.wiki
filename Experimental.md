# EXPERIMENTAL card types
Until I am happy with the possible formats,
**THIS FORMAT IS SUBJECT TO CHANGE, USE WITH CAUTION.**

## Targeted Sentence Card (TSC)
* Officially defined [here](https://tatsumoto.neocities.org/blog/discussing-various-card-templates.html#targeted-sentence-cards-or-mpvacious-cards)
* the display is the same as a sentence card, but you highlight the word
* you only test the word

## Fallback Card
* Officially defined [here](https://tatsumoto.neocities.org/blog/discussing-various-card-templates.html#fallback-cards)
* This is a word card, but allows seeing the sentence if you require additional context, by hovering over the word.
* The main difference between this and a vocab card is that you do NOT fail the card if you require the sentence to understand the word.
* how to tell the difference between a hybrid card and a vocab card: a yellow underline is present under the word for a hybrid card

## Hybrid (Vocab) Card
* similar to the above, but you test different things
* how to test:
  * guess the reading (and pitch accent, if available) without clicking the the word
  * after guessing the reading:
    * if you already know / can guess the meaning, you don't have to click
    * otherwise, click the word and test as if it was a TSC
* the main difference between the fallback card is that if you don't get the reading before revealing
  the sentence, then you fail the card
* how to tell the difference between hybrid word and hybrid sentence: the underline will be white instead of yellow

## Hybrid (Sentence) Card
* functionally the same as the above, but you test different things
* how to test:
  * guess the reading (and pitch accent, if available) without clicking the the word
  * after guessing the reading, click the word and test as if it was a sentence card
* how to tell the difference between hybrid vocab and hybrid sentence: the underline will be green


## accessing all the valid card types
* TODO may separate into fields based off of card type, just to make this table less confusing
* current motivation between these fields is to make as many card types as possible, even if some are unused

**fields based off of functionality:**

| Display Sentence | Highlight Word | Shows word & sentence | Hover | Result (Card Type) |
|------------------|----------------|-----------------------|-------|--------------------|
|                  |                |                       |       | Vocab Card         |
| x                |                |                       |       | Sentence Card      |
| x                | x              |                       |       | TSC                |
|                  |                | x                     |       | Hybrid Sentence    |
|                  | x              | x                     |       | Hybrid Vocab       |
|                  | x              | x                     | x     | Fallback Card      |
* easier to program and extend to create new card types
* more difficult to create the proper type for the user

**fields based off of card type:** (using this for now)

| IsSentenceCard | IsTargetedContextCard | IsHybridCard | IsFallbackCard | Result (Card Type) |
|----------------|-----------------------|--------------|----------------|--------------------|
|                |                       |              |                | Vocab Card         |
| x              |                       |              |                | Sentence Card      |
|                | x                     |              |                | TSC                |
|                |                       | x            |                | Hybrid Vocab       |
| x              |                       | x            |                | Hybrid Sentence    |
|                |                       |              | x              | Fallback Card      |


## Order:
* TSC
* Fallback
* Hybrid
* Sentence
* (default) Vocab



## discussion of the various card types so far
* will likely remove this section at some point, or if not, have to clean up
* table below is just gut intuition for now

|  Card Type  | Retention  | Review Time | Difficulty | Retention outside Anki |
|-------------|------------|-------------|------------|------------------------|
| Vocab       | ＊＊       | ＊          | ＊＊＊＊＊ | ＊＊＊＊＊             |
| Sentence    | ＊＊＊＊＊ | ＊＊＊＊＊  | ＊＊＊     | ＊＊＊                 |
| Fallback    | ＊＊＊＊＊ | ＊＊        | ＊         | ＊＊＊＊               |
| Hybrid (V)  | ＊＊＊     | ＊＊        | ＊＊＊＊   | ＊＊＊＊＊             |
| Hybrid (S)  | ＊＊＊     | ＊＊＊＊＊  | ＊＊＊     | ＊＊＊＊＊             |
| TSC         | ＊＊＊＊＊ | ＊          | ＊         | ＊＊＊                 |

disambiguation: (1 star to 5 stars)
* retention: low retention ー high retention, in anki
* review time: takes little to review ー takes a long time to review
* difficulty: easy difficulty ー hard difficulty

motivation behind the new card types:
* motivation behind vocab cards:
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

* motivation behind hybrid (word) cards:
  * very similar to vocab cards
  * recognize the word without context to avoid context-dependent memories
  * slightly easier than vocab cards 
  * great when:
     * you want to test a word but requires context, or when want to make a vocab card easier
  * drawback: slightly increases review time and difficulty compared to sentence cards
  * TODO: make this the "default" for myself personally, outside concrete nouns

* motivation behind hybrid (sentence) cards:
  * very similar to hybrid (word) cards but also tests the entire sentence
  * great when:
     * you want to test a sentence, and
     * tested word is at the far end of the sentence, and
     * it contains kanji that I don't recognize / not familiar with
  * yes, it covers only a very specific use case
  * drawback: greatly increases review time (about the same as a sentence card) and difficulty compared to sentence cards

* motivation behind TSCs:
  * great when:
     * you want to test a word, and
     * the tested word requires context to understand, and
     * you are already familiar with the reading of the word

* motivation behind fallback cards (compared to word cards):
  * explained in the fallback card post
  * great overall card type for when the tested word does not fall into any of the above categories
  * tl;dr faster reviews with the benefits of sentence cards (context)
  * drawback: slightly increases review time compared to word cards


current flowchart:
* what do you want to test?
    * *(sentence)* -> do you think you will create context-based memories for this tested word?
        * *(yes)* -> **hybrid (sentence) card**
        * *(no)* -> **regular sentence card**
    * *(word)* -> is it a concrete noun?
        * *(yes)* -> **vocab card** or **hybrid (word) card**
        * *(no)* -> does it require context to understand?
            * *(yes)* -> do you already know the reading?
                * *(yes)* -> **TSC**
                * *(no)* -> **hybrid (word) card**
            * *(no)* -> do you suspect it will be difficult?
                * *(yes)* -> **fallback**
                * *(no)* -> **hybrid (word) card**

The above flowchart has sections based on perceived difficulty,
which is difficult to assess during card creation, and can really only be assessed
during the anki reviews.
The next flowchart is a simplified version of the above specifically during card creation
(to prevent headaches and all)

* what do you want to test?
    * *(sentence)* -> **regular sentence card**
    * *(word)* -> is it a concrete noun?
        * *(yes)* -> **vocab card**
        * *(no)* -> **hybrid (word) card**

<!--

| *IsHybridCard              | (EXPERIMENTAL, SUBJECT TO CHANGE) A hybrid word/sentence card type. Explained under card types (TODO link) <br> *Default:* Tests only the word (i.e. the default card is a vocab card). <br> *Note:* A card can only be one of: Hybrid, Sentence, Vocab. If a card is marked as a Sentence and Hybrid card in the fields, it will be a Hybrid card only.|
| *HybridIsSentenceCard      | Changes the hybrid card into a sentence hybrid card. Explained under card types (TODO link). |

-->

