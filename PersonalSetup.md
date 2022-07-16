Welcome to my personal setup page!
This will contain condense, usually point form information on how to get my exact setup,
and this section will be in continuous flux so long as I am learning japanese.

If you want to use this note type,
I recommend looking at the other pages of the wiki,
as points will be better explained.



# Setup
## Anki
plugins:
- `1344485230 1225470483 2055492159 580654285`
    - ajt furigana / ajt pitch accent / ankiconnect / local forvo
    - config under normal setup page
    - custom audio sources: `http://localhost:8770/?expression={expression}&reading={reading}`
- local audio plugin w/ sqlite
    - get audio zips from existing computer / backup
    ```
    .
    ├── jpod_alternate_files
    │   └── よむ - 読む.mp3
    │   └── ...
    ├── jpod_files
    │   └── よむ - 読む.mp3
    │   └── ...
    └── nhk16_files
        ├── audio
        │   └── 20170616125910.aac
        │   └── ...
        └── entries.json
    ```
- forvo plugin


## Yomichan
- import settings from an existing computer / backup drive
- [TMW dicts](https://learnjapanese.link/dictionaries)
- Yomichan settings →  "Popup Appearance":
  - "Compact glossaries": on
  - "Compact tags": off,


#### custom css (monolingual, popup css):

```
li.definition-item[data-dictionary='JMdict (English)'] .gloss-list {
  opacity: 0;
}
li.definition-item[data-dictionary='JMdict (English)']:hover .gloss-list {
  opacity: 1;
}

li.definition-item[data-dictionary='新和英'] .gloss-list {
  opacity: 0;
}
li.definition-item[data-dictionary='新和英']:hover .gloss-list {
  opacity: 1;
}


li.definition-item[data-dictionary='NHK日本語発音アクセント新辞典'] {
  display: none;
}


li.pronunciation-group[data-dictionary='アクセント辞典'] {
  display: none;
}
li.pronunciation-group[data-dictionary='Kanjium'] {
  display: none;
}


button[title^="Add reading"] {
  display:none;
}
```


#### custom css (bilingual, popup css):
```
li.definition-item[data-dictionary='旺文社国語辞典 第十一版'] {
  display: none;
}
li.definition-item[data-dictionary='明鏡国語辞典'] {
  display: none;
}
li.definition-item[data-dictionary='ハイブリッド新辞林'] {
  display: none;
}
li.definition-item[data-dictionary='新明解国語辞典 第五版'] {
  display: none;
}
li.definition-item[data-dictionary='デジタル大辞泉'] {
  display: none;
}
li.definition-item[data-dictionary='漢字源'] {
  display: none;
}
li.definition-item[data-dictionary='実用日本語表現辞典'] {
  display: none;
}

li.definition-item[data-dictionary='NHK日本語発音アクセント新辞典'] {
  display: none;
}


li.pronunciation-group[data-dictionary='アクセント辞典'] {
  display: none;
}
li.pronunciation-group[data-dictionary='Kanjium'] {
  display: none;
}

button[title^="Add reading"] {
  display:none;
}
```



|  Anki Fields               | Yomichan Format                                   |
|----------------------------|---------------------------------------------------|
|  Key                       | `{expression}`                                    |
|  Word                      | `{expression}`                                    |
|  WordReading               | `{furigana-plain}`                                |
|  WordPitch                 |                                                   |
|  PrimaryDefinition         | `{glossary-monolingual-first}`                    |
|  Sentence                  | `{cloze-prefix}<b>{cloze-body}</b>{cloze-suffix}` |
|  SentenceReading           |                                                   |
|  AltDisplay                |                                                   |
|  AltDisplayPASentenceCard  |                                                   |
|  AdditionalNotes           |                                                   |
| *IsSentenceCard            |                                                   |
| *IsClickCard               | `1`                                               |
| *IsHoverCard               |                                                   |
| *ForceHighlightSentence    |                                                   |
| *PASeparateWordCard        |                                                   |
| *PASeparateSentenceCard    | `1`                                               |
| *PATestOnlyWord            |                                                   |
| *PADoNotTest               |                                                   |
| *PADoNotShowInfoLegacy     |                                                   |
| *SeparateClozeDeletionCard |                                                   |
|  Hint                      |                                                   |
|  HintNotHidden             |                                                   |
|  Picture                   |                                                   |
|  WordAudio                 | `{audio}`                                         |
|  SentenceAudio             |                                                   |
|  Graph                     | `{pitch-accent-graphs}`                           |
|  Position                  | `{pitch-accent-positions}`                        |
|  PASilence                 | `[sound:silence.wav]`                             |
|  FrequenciesStylized       | `{freq-stylized}`                                 |
|  SecondaryDefinition       | `{glossary-bilingual-first}`                      |
|  ExtraDefinitions          | `{glossary-extra}`                                |
|  Comment                   |                                                   |

