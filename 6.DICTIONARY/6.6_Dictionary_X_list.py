# Here we see that there is a huge dictionary in which we want to see that is there is any friend
favorite_languages = {
    "jen" : "python",
    "sarah" : "c",
    "edward" : "rust",
    "phil" : "python",
}
friends = ["sarah","phil"]
for favorite_language in favorite_languages.keys():
    if favorite_language in friends : 
        language = favorite_languages[favorite_language]
        print(f"Hi {favorite_language},i see you love {language}")
    else : 
        print(f"Hi {favorite_language}")