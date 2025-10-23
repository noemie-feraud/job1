def my_long_word (longueur_minimale, phrase):
    
    phrase_propre = phrase.replace(",", "")
    
    mots = phrase_propre.split()
    
    resultat_final = []
    
    for mot in mots:
        
        if len(mot) > longueur_minimale:
            
            resultat_final.append(mot)
    
    return resultat_final

taille_voulue = 3
ma_phrase = "La peur est le chemin vers le côté obscur, la peur mène la colère, la colère mène à la haine"

mots_trouves = my_long_word(taille_voulue, ma_phrase)

print(mots_trouves)