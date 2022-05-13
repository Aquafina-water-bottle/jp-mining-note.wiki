Remember that all cards are fully customizable!
You are absolutely free to tear the code apart and make these card formats your own.



# How do I get rid of all of this pitch accent info?
TODO
* link to "don't want to test pitch accent" section




# How do I change the default value of a binary field?
There are two main options here:

**Option A:** You can simply fill the field in Yomichan.
When any new card is created, the option will be defaulted to true.

If you have many existing cards that you want to change,
this approach will then require batch changes to the cards.
To do Anki batch editing, you can either use plugins or do python scripting.
I personally use the latter, with some example scripts here (TODO).


**Option B:** To completely change the default value without requiring to fill the field,
you can rename the field to make more sense and swap all instances of `#` with `^`, and visa versa.
For example, if your goal is to make the cards a sentence card by default,
here are the following steps:
* Rename the field `IsSentenceCard` →  `IsVocabCard`
* Replace all instances of `{{#IsVocabCard}}` →  `{{^IsVocabCard}}`
* Replace all instances of `{{^IsVocabCard}}` →  `{{#IsVocabCard}}`



# What is the point of the `PASilence` field?
TODO hack, see reference


# How would I transition to test pitch accent with this note type?
TODO
* starting to test pitch accent? (what I recommend) create separate cards
   * word -> word (and sentence if fully understood now)
   * sentence -> word/sentence
   * all future cards test word pitch accent



