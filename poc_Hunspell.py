import hunspell

hp = hunspell.HunSpell('./index.dic', './index.aff')

print(hp.spell('saudar'))  