import enum

#class Const(enum.Enum):
#    SAME = enum.auto()

FIELDS = {
    "Key": {
        "auto_fill": True,
        "customize": False,
        "setup": "{expression}",
        "anime_cards_import": "front",
    },

    "Word": {
        "auto_fill": True,
        "customize": False,
        "setup": "{expression}",
        "anime_cards_import": "front",
    },

    "WordReading": {
        "auto_fill": True,
        "customize": False,
        "setup": "{furigana-plain}",
        "anime_cards_import": "Reading",
    },

    "WordPitch": {
        "auto_fill": True,
        "customize": False,
        "setup": "",
    },

    "PrimaryDefinition": {
        "auto_fill": True,
        "customize": False,
        "setup": "{jpmn-primary-definition}",
        "anime_cards_import": "Glossary",
    },

    "Sentence": {
        "auto_fill": True,
        "customize": False,
        "setup": "{cloze-prefix}<b>{cloze-body}</b>{cloze-suffix}",
    },

    "SentenceReading": {
        "auto_fill": True,
        "customize": False,
        "setup": "",
    },

    "AltDisplay": {
        "auto_fill": False,
        "customize": False,
        "setup": "",
    },

    "AltDisplayPASentenceCard": {
        "auto_fill": False,
        "customize": False,
        "setup": "",
    },

    "AdditionalNotes": {
        "auto_fill": False,
        "customize": False,
        "setup": "",
    },

    "IsSentenceCard": {
        "auto_fill": False,
        "customize": True,
        "setup": "",
    },

    "IsClickCard": {
        "auto_fill": False,
        "customize": True,
        "setup": "",
        "personal_setup": "1",
    },

    "IsHoverCard": {
        "auto_fill": False,
        "customize": True,
        "setup": "",
    },

    "IsTargetedSentenceCard": {
        "auto_fill": False,
        "customize": True,
        "setup": "",
    },

    "PAShowInfo": {
        "auto_fill": False,
        "customize": True,
        "setup": "",
        "personal_setup": "1",
    },

    "PASeparateWordCard": {
        "auto_fill": False,
        "customize": True,
        "setup": "",
    },

    "PASeparateSentenceCard": {
        "auto_fill": False,
        "customize": True,
        "setup": "",
    },

    "PATestOnlyWord": {
        "auto_fill": False,
        "customize": True,
        "setup": "",
        "personal_setup": "1",
    },

    "PADoNotTest": {
        "auto_fill": False,
        "customize": True,
        "setup": "",
    },

    "SeparateClozeDeletionCard": {
        "auto_fill": False,
        "customize": True,
        "setup": "",
    },

    "Hint": {
        "auto_fill": False,
        "customize": False,
        "setup": "",
    },

    "HintNotHidden": {
        "auto_fill": False,
        "customize": False,
        "setup": "",
        "anime_cards_import": "Hint",
    },

    "Picture": {
        "auto_fill": True,
        "customize": False,
        "setup": "",
        "anime_cards_import": "Picture",
    },

    "WordAudio": {
        "auto_fill": True,
        "customize": False,
        "setup": "{audio}",
        "anime_cards_import": "WordAudio",
    },

    "SentenceAudio": {
        "auto_fill": True,
        "customize": False,
        "setup": "",
        "anime_cards_import": "SentenceAudio",
    },

    "PAGraphs": {
        "auto_fill": True,
        "customize": False,
        "setup": "{jpmn-pitch-accent-graphs}",
        "anime_cards_import": "Graph",
    },

    "PASilence": {
        "auto_fill": True,
        "customize": False,
        "setup": "[sound:silence.wav]",
    },

    "FrequenciesStylized": {
        "auto_fill": True,
        "customize": False,
        "setup": "{jpmn-frequencies}",
    },

    "SecondaryDefinition": {
        "auto_fill": True,
        "customize": False,
        "setup": "{jpmn-secondary-definition}",
    },

    "ExtraDefinitions": {
        "auto_fill": True,
        "customize": False,
        "setup": "{jpmn-extra-definitions}",
    },

    "UtilityDictionaries": {
        "auto_fill": True,
        "customize": False,
        "setup": "{jpmn-utility-dictionaries}",
    },

    "Comment": {
        "auto_fill": False,
        "customize": False,
        "setup": "",
    },

}
