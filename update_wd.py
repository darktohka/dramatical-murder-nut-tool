import json
wd = json.load(open("world_dictionary.json"))

wd["story_events"]["dm0140"] = {
    "summary": "Aoba reflects on Midorijima history from the balcony. Toue Corporation built Platinum Jail, pushed residents out. Aoba plays the mysterious old RPG game from the email on his Coil.",
    "characters": ["蒼葉", "蓮"],
    "locations": ["Aoba's house"]
}
wd["story_events"]["dm0150"] = {
    "summary": "Next day at Hum-Drum. Aoba has a bad headache. Mr. Haga asks him to do an express delivery to the east quarter.",
    "characters": ["蒼葉", "羽賀", "凡人くん"],
    "locations": ["Hum-Drum Junk"]
}
wd["story_events"]["dm0160"] = {
    "summary": "Aoba walks through Koujaku territory. Sees Beni-Shigure tags. Meets Koujaku with his fangirls. They walk together briefly. The fangirls comment on his long hair.",
    "characters": ["蒼葉", "蓮", "紅雀", "ベニ", "紅雀メンバーA", "ファンの女子A", "ファンの女子B"],
    "locations": ["Aoyagi Street", "East Quarter"]
}

wd["character_speech_logs"]["紅雀"]["translation_notes"].append(
    "dm0160: With fangirls. Flirty, protective of women. Notices Aoba looks sick. Mentions walking fans home."
)
wd["character_speech_logs"]["ファンの女子Ａ"] = {
    "en_name": "Fan Girl A",
    "tone": "Giggly, excitable, defends Koujaku.",
    "speech_patterns": ["Short excited phrases", "Kyaaa sounds", "Defends Koujaku's honor"],
    "translation_notes": ["dm0160: Koujaku fan. Comments on Aoba's long hair.", "dm0060: With another fan and Koujaku."]
}
wd["character_speech_logs"]["ファンの女子Ｂ"] = {
    "en_name": "Fan Girl B",
    "tone": "Giggly, excitable, perceptive.",
    "speech_patterns": ["Short excited phrases", "Notices details others miss"],
    "translation_notes": ["dm0160: Notices Aoba's long hair first. Says it's cute.", "dm0060: With another fan and Koujaku."]
}
wd["character_speech_logs"]["ベニ"] = {
    "en_name": "Beni",
    "tone": "Playful, wise-cracking.",
    "speech_patterns": ["Short quips", "Says man must accept women's affection"],
    "translation_notes": ["dm0160: Koujaku's Allmate. Brief lines."]
}
wd["character_speech_logs"]["紅雀メンバーＡ"] = {
    "en_name": "Beni-Shigure Member A",
    "tone": "Casual, friendly.",
    "speech_patterns": ["Short greeting"],
    "translation_notes": ["dm0160: Greets Aoba on the street."]
}

wd["character_names"]["ベニ"] = {"en": "Beni", "notes": "Koujaku's Allmate. A white bird-like drone."}
wd["character_names"]["紅雀メンバーＡ"] = {"en": "Beni-Shigure Member A", "notes": "Casual gang member."}
wd["terms"]["Beni-Shigure"] = {"hu": "Beni-Shigure", "notes": "Koujaku's Rib gang. Name kept as-is. The Crimson Rain."}

json.dump(wd, open("world_dictionary.json", "w"), ensure_ascii=False, indent=2)
print("Updated world dictionary")
