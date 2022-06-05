
# Motivation
In short, I could not find a note type that I liked the appearance of,
and very few note types had much functionality to change what is being tested.
This note type has the unique capability of having many ways of testing
exactly what you want to test on the front display, which has personally helped
me decrease review times while simultaneously increasing retention.

This note type is the culmination of many hours of work, experimentation,
and a bunch of ideas from various people to create a very powerful and flexible note type.


# Card Types Summary
The main two card types that will be shown here are the well known vocab and sentence cards.
Vocab cards have only the tested word/phrase at the front,
whereas a sentence card has the full sentence at the front side.
More card types are described here (TODO), but for the purpose of showing off the
card features,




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
    * I personally use this to highlight the specific words or content of the definition that matches the context of the word.
* Many collapsible sections exist to reduce vertical space usage.
* The image size is automatically adjusted based off of the length of the definition
  and the aspect ratio of the image.
  Ideally, images should a 1:1 aspect ratio or wider, and 16:9 works the best.


