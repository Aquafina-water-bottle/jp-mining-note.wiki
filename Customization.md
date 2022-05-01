TODO add further details
TODO put this in some other document

## Changing default value for a binary field
* option A: rename field, swap `#` and `^` in card type
* option B: just default in yomichan
  * may require batch scripting to change existing cards, TODO show sample python code of batch scripting

## Customization Tips
* not testing pitch accent? set `PADoNotShowInfoLegacy` to filled (or change default value)
* Want to make the default card a sentence card? Change default value of `IsSentenceCard`.
* starting to test pitch accent? (what I recommend) create separate cards
   * word -> word (and sentence if fully understood now)
   * sentence -> word/sentence
   * all future cards test word pitch accent
* Remember that anki cards are fully customizable!
   Feel free to use as much or as little of of my cards as you want!



# Other

## Anki Tips
* how to remove empty cards (link to anki)
* editing a field's html: ctrl+shift+x
* want to add a duplicate word? Change the `Word` field to something different and add the card
   * If the card was a vocab card, make sure to change the `AltDisplay` field to match the word

## Other Resources
* animecards site
* themoeway -> yomichan section
* https://ankiweb.net/shared/info/1557722832
* https://github.com/Ajatt-Tools/AnkiNoteTypes


