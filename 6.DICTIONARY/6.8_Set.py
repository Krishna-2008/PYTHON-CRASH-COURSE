# What happen if have same key or value and dont repete them here we come the new function set
favorite_languages = {
    "jen" : "python",
    "sarah" : "c",
    "edward" : "rust",
    "phil" : "python",
}
for favorite_language in set(favorite_languages.values()) : 
    print(favorite_language)
